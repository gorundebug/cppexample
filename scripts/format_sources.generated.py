#!/usr/bin/env python3
"""Format the source files of an unpacked archive before they are merged.

Formatters run in small Docker images with pinned versions and use the settings
of the project: its .clang-format, .prettierrc, pyproject.toml, rustfmt.toml and
.golangci.yml. Sources travel through stdin and stdout, so no directory has to be
shared with Docker. Only the unpacked archive is changed, never the project.
"""

import argparse
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tarfile
from pathlib import Path, PurePosixPath

SCRIPTS = Path(__file__).resolve().parent
DOCKERFILE = SCRIPTS / "format-sources.generated.Dockerfile"
RUNNER = SCRIPTS / "format-sources.generated.sh"
PROXY = SCRIPTS / "docker-dependency-proxy.generated.sh"
INTEGRITY = "scripts/architecture-integrity.generated.json"
CONTROL = ".servicegen-format"
LANGUAGES = {
    ".go": "go",
    ".c": "cpp", ".cc": "cpp", ".cpp": "cpp", ".cxx": "cpp",
    ".h": "cpp", ".hh": "cpp", ".hpp": "cpp", ".hxx": "cpp",
    ".py": "python",
    ".rs": "rust",
    ".ts": "typescript", ".tsx": "typescript", ".mts": "typescript", ".cts": "typescript",
}
SETTINGS = {
    "go": {"go.mod", ".golangci.yml", ".golangci.yaml"},
    "cpp": {".clang-format", "_clang-format", ".clang-format-ignore"},
    "python": {"pyproject.toml", "ruff.toml", ".ruff.toml"},
    "rust": {"Cargo.toml", "rustfmt.toml", ".rustfmt.toml"},
    "typescript": {"package.json", ".prettierignore", ".editorconfig"},
}
# Project tooling that servicegen maintains; languages of the services do not own it.
TOOLING = {"scripts", "docker-bundle"}
IGNORED_DIRECTORIES = {
    ".git", ".servicegen", ".dependencies", ".artifacts", ".cache", ".venv",
    ".local-dependencies", "__pycache__", "build", "dist", "dist-test",
    "node_modules", "target", "tmp", "tools",
}
BUILD_ARGUMENTS = (
    "DEPENDENCY_DOCKER_REGISTRY", "GOPROXY", "GOSUMDB", "NPM_CONFIG_REGISTRY",
    "PIP_INDEX_URL", "PIP_TRUSTED_HOST",
)


class FormatError(Exception):
    pass


def is_setting(name, language):
    if language == "typescript" and (name.startswith(".prettierrc") or name.startswith("prettier.config.")):
        return True
    return name in SETTINGS[language]


def read_actions(path):
    actions = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        action, relative = line.split("\t", 1)
        actions[relative] = action
    return actions


def effective_settings(incoming, project, actions, language):
    """Return the settings that will be in the project after the merge."""
    settings = {
        relative: incoming / relative
        for relative in actions
        if is_setting(PurePosixPath(relative).name, language)
    }
    for directory, directories, names in os.walk(project):
        directories[:] = sorted(set(directories) - IGNORED_DIRECTORIES)
        for name in names:
            path = Path(directory, name)
            relative = path.relative_to(project).as_posix()
            if is_setting(name, language) and actions.get(relative, "SKP") == "SKP" and path.is_file():
                settings[relative] = path
    return {relative: path.read_bytes() for relative, path in settings.items()}


def nearest(relative, settings, names):
    for directory in PurePosixPath(relative).parents:
        for name in names:
            body = settings.get((directory / name).as_posix())
            if body is not None:
                yield body.decode("utf-8", errors="replace")


def go_local_prefixes(relative, settings):
    """goimports takes the local import prefix as an argument, not from a file."""
    for body in nearest(relative, settings, (".golangci.yml", ".golangci.yaml")):
        block = re.search(r"^([ \t]*)local-prefixes:[ \t]*\n((?:\1[ \t]*-[ \t]*\S+[ \t]*\n?)+)", body, re.MULTILINE)
        if block:
            return ",".join(value.strip("\"'") for value in re.findall(r"-[ \t]*(\S+)", block.group(2)))
        break
    for body in nearest(relative, settings, ("go.mod",)):
        module = re.search(r"^module[ \t]+(\S+)", body, re.MULTILINE)
        if module:
            return module.group(1).strip('"')
    return ""


def rust_edition(relative, settings):
    """rustfmt does not read the edition from Cargo.toml without Cargo."""
    for body in nearest(relative, settings, ("Cargo.toml",)):
        edition = re.search(r'^edition[ \t]*=[ \t]*"(\d{4})"', body, re.MULTILINE)
        if edition:
            return edition.group(1)
    return "2021"


def format_option(language, relative, settings):
    if language == "go":
        return go_local_prefixes(relative, settings)
    if language == "rust":
        return rust_edition(relative, settings)
    return ""


def docker_environment():
    """Use the shared package proxy of the project when it is enabled."""
    if not os.environ.get("DEPENDENCY_PROXY_DIR") or not PROXY.is_file():
        return dict(os.environ)
    output = subprocess.run(
        ["bash", str(PROXY), "--print-environment"], check=True, stdout=subprocess.PIPE,
    ).stdout
    return dict(entry.split("=", 1) for entry in os.fsdecode(output).split("\0") if "=" in entry)


def run_docker(arguments, **options):
    try:
        return subprocess.run(["docker", *arguments], check=False, **options)
    except OSError as error:
        raise FormatError(f"Docker is not available: {error}") from error


def digest(data):
    return hashlib.sha256(data).hexdigest()


def image_definition(language):
    """Return the part of the Dockerfile that builds one language.

    The image name depends on this text only, so another language or a new
    generator version does not rebuild the image.
    """
    header, *stages = re.split(r"(?m)^(?=FROM )", DOCKERFILE.read_text(encoding="utf-8"))
    names = {f"{language}-tools", language}
    selected = [stage.strip() for stage in stages if stage.splitlines()[0].rsplit(" AS ", 1)[-1].strip() in names]
    if not selected:
        raise FormatError(f"{DOCKERFILE.name} has no {language} stage")
    arguments = [line for line in header.splitlines() if line.startswith("ARG ")]
    return "\n".join([*arguments, *selected]).encode("utf-8") + b"\n"


def prepare_image(language, environment):
    definition = image_definition(language)
    image = f"servicegen-format-{language}:{digest(definition)[:16]}"
    present = run_docker(["image", "inspect", image], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    if present.returncode == 0:
        return image
    print(f"Building the {language} formatter image {image}", flush=True)
    command = ["build", "--tag", image, "--add-host", "host.docker.internal:host-gateway"]
    for name in BUILD_ARGUMENTS:
        if environment.get(name) and re.search(rf"(?m)^ARG {name}\b", definition.decode("utf-8")):
            command += ["--build-arg", f"{name}={environment[name]}"]
    result = run_docker(
        [*command, "-"], env=environment, input=definition, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    if result.returncode != 0:
        tail = "\n".join(result.stdout.decode("utf-8", errors="replace").splitlines()[-20:])
        raise FormatError(f"cannot build the {language} formatter image:\n{tail}")
    return image


def pack(sources, settings, files):
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w") as archive:
        for relative, body in [*settings.items(), *sources.items(), (f"{CONTROL}/files", files)]:
            member = tarfile.TarInfo(relative)
            member.size = len(body)
            archive.addfile(member, io.BytesIO(body))
    return buffer.getvalue()


def format_language(language, relatives, incoming, project, actions, environment):
    """Return changed file bodies and the messages of the formatter."""
    settings = effective_settings(incoming, project, actions, language)
    sources = {relative: (incoming / relative).read_bytes() for relative in relatives}
    files = "".join(
        f"{format_option(language, relative, settings)}\0{relative}\0" for relative in relatives
    ).encode("utf-8")
    image = prepare_image(language, environment)
    result = run_docker(
        [
            "run", "--rm", "--interactive", "--network", "none", image,
            "bash", "-c", RUNNER.read_text(encoding="utf-8"), "format-sources", language,
        ],
        input=pack(sources, settings, files), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    messages = result.stderr.decode("utf-8", errors="replace").strip()
    if result.returncode != 0:
        raise FormatError(f"the {language} formatter failed with exit code {result.returncode}: {messages}")
    formatted = {}
    with tarfile.open(fileobj=io.BytesIO(result.stdout)) as archive:
        for member in archive:
            relative = member.name.removeprefix("./")
            if relative in sources and member.isfile():
                formatted[relative] = archive.extractfile(member).read()
    if formatted.keys() != sources.keys():
        raise FormatError(f"the {language} formatter did not return every file")
    return {name: body for name, body in formatted.items() if body != sources[name]}, messages


def update_integrity(incoming, changed):
    """Record the digests of the formatted generated files."""
    path = incoming / INTEGRITY
    if not path.is_file():
        return
    manifest = json.loads(path.read_text(encoding="utf-8"))
    files = manifest["files"]
    for relative, body in changed.items():
        if relative not in files:
            continue
        if files[relative] != digest((incoming / relative).read_bytes()):
            raise FormatError(f"the archive is damaged: unexpected digest of {relative}")
        files[relative] = digest(body)
    path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--incoming", type=Path, required=True, help="root of the unpacked archive")
    parser.add_argument("--project", type=Path, required=True, help="project that receives the merge")
    parser.add_argument("--actions", type=Path, required=True, help="merge action and path of every incoming file")
    arguments = parser.parse_args()
    actions = read_actions(arguments.actions)
    groups = {}
    for relative, action in sorted(actions.items()):
        path = PurePosixPath(relative)
        language = LANGUAGES.get(path.suffix)
        if action != "SKP" and language and not TOOLING.intersection(path.parts[:-1]):
            groups.setdefault(language, []).append(relative)
    if not groups:
        return 0
    try:
        environment = docker_environment()
        changed = {}
        for language, relatives in sorted(groups.items()):
            result, messages = format_language(
                language, relatives, arguments.incoming, arguments.project, actions, environment,
            )
            changed.update(result)
            print(f"  {language}: {len(relatives)} files checked, {len(result)} formatted")
            if messages:
                print(f"  {language}: some files were left as generated:\n{messages}")
        update_integrity(arguments.incoming, changed)
        for relative, body in changed.items():
            (arguments.incoming / relative).write_bytes(body)
    except (FormatError, OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        print(f"[SG_MERGE_FORMAT_FAILED] {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
