#!/usr/bin/env python3
"""Deterministic Service Architect implementation and task checks.

This file and its rule catalog are shipped by servicegen. The project-specific
index is produced from actual template output receipts and the graph model.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

from architecture_syntax_generated import Syntax, parser_for, scan_task, scaffold_test, has_rust_inline_test


CATALOG = Path(__file__).with_name("architecture-rules.generated.json")
if not CATALOG.is_file():
    CATALOG = Path(__file__).with_name("architecture-rules.json")
INDEX = "spec/tasks.generated.json"
INTEGRITY = "scripts/architecture-integrity.generated.json"
MERGE_FILE_HOOK = "scripts/merge_file.sh"
MERGE_POST_HOOK = "scripts/merge_post.sh"
MERGE_POST_MANAGED = "scripts/merge-post-managed.txt"
PROGRESS = "spec/progress.md"
EVIDENCE = "spec/verification.json"
BASELINE = "spec/task-baseline.json"
CODE_SUFFIXES = {".go", ".py", ".ts", ".tsx", ".rs", ".cpp", ".cc", ".cxx", ".hpp", ".h", ".hh"}
FINGERPRINT_SUFFIXES = CODE_SUFFIXES | {
    ".json", ".toml", ".yaml", ".yml", ".mod", ".sum", ".lock", ".proto", ".sql", ".mk", ".sh", ".cmake", ".txt",
}
SKIP_DIRS = {".git", ".servicegen", ".service-architect", ".venv", "venv", "tools", "node_modules", "__pycache__",
             "build", "dist", "target", ".dependencies", ".artifacts", ".cache", ".pytest_cache", ".mypy_cache", ".ruff_cache"}
TASK_HEADING = re.compile(r"^# Task(?: \d+/\d+)?: `([^`]+)`$", re.M)
TASK_FIELD = re.compile(r"^\|\s*([^|]+?)\s*\|\s*`([^`]+)`\s*\|$", re.M)
CHECKBOX = re.compile(r"^- \[([ xX])\] (.*)$", re.M)
COMPLETE = re.compile(r"^- \[x\] (\S+/task(?:\d+|-[^\s/]+)\.md)[ \t]+[-–—][ \t]+(.+?)[ \t]+[-–—][ \t]+(.+?)[ \t]+[-–—][ \t]+done[ \t]*$", re.M)
RUN = re.compile(r"^Run `([^`]+)`")
# Accept only known generated commands, never arbitrary shell text in a task.
VERIFICATION_COMMANDS = {
    "make test": ("make", "test"),
    "cargo test --workspace --all-targets": ("make", "test"),
    "./scripts/python/test.generated.sh": ("make", "test"),
    "./scripts/test.generated.sh": ("make", "test"),
    "./scripts/python/typecheck.generated.sh": ("make", "python-lint"),
    # The root target also checks the tasks, which cannot be complete yet.
    "make lint": ("make", "python-lint"),
    "make build": ("make", "build"),
    "make integration-test": ("make", "integration-test"),
}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_json(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Expected a JSON object in {path.name}")
    return data


def confined(project: Path, relative: str) -> Path:
    path = (project / relative).resolve()
    if not path.is_relative_to(project) or path == project:
        raise ValueError(f"Path escapes the project: {relative}")
    return path


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def task_fields(document: str) -> dict:
    header = re.split(r"^## ", document, maxsplit=1, flags=re.M)[0]
    return dict(TASK_FIELD.findall(header))


def update_checklist(document: str, replacement):
    return re.sub(r"(^## Checklist[ \t]*\n)(.*?)(?=^## |\Z)",
                  lambda match: match.group(1) + CHECKBOX.sub(replacement, match.group(2)),
                  document, count=1, flags=re.M | re.S)


def stable_document(text: str) -> str:
    return update_checklist(text, lambda match: "- [ ] " + match.group(2))


def progress_identity(task: dict) -> tuple[str, str, str]:
    return task["owner"], task["name"], task["language"]


def completed(progress: str) -> set[tuple[str, str, str]]:
    return {(Path(path).parts[0], name, language) for path, name, language in COMPLETE.findall(progress)}


def task_entry(task: dict) -> str:
    return f'- [x] {task["path"].removeprefix("spec/")} — {task["name"]} — {task["language"]} — done'


def git(project: Path, *args: str) -> bytes:
    result = subprocess.run(["git", "-C", str(project), *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    if result.returncode:
        raise ValueError(result.stderr.decode(errors="replace").strip() or "Git command failed")
    return result.stdout


def path_list(data: bytes) -> set[str]:
    return {os.fsdecode(name) for name in data.split(b"\0") if name}


def changed_files(project: Path, base: str | None) -> tuple[set[str], str | None]:
    try:
        git(project, "rev-parse", "--verify", "HEAD")
    except (OSError, ValueError):
        if base:
            raise ValueError(f"Cannot compare against {base}: project has no Git HEAD")
        return set(), None
    revision = base or os.environ.get("CI_MERGE_REQUEST_DIFF_BASE_SHA") or os.environ.get("SA_ARCHITECTURE_BASE") or "HEAD"
    git(project, "rev-parse", "--verify", f"{revision}^{{commit}}")
    changed = path_list(git(project, "diff", "--name-only", "--no-renames", "-z", "--relative", revision, "--", "."))
    changed |= path_list(git(project, "ls-files", "--others", "--exclude-standard", "-z", "--", "."))
    return changed, revision


def without_checklist_updates(project: Path, index: dict, changed: set[str], base: str | None) -> set[str]:
    """A new generator version may add a checklist item to every task. That does
    not change the function, so such a task needs no new verification by itself."""
    paths = sorted(changed & {task["path"] for task in index["tasks"]})
    if not base or not paths:
        return changed
    result = subprocess.run(["git", "-C", str(project), "cat-file", "--batch"], capture_output=True, check=False,
                            input="".join(f"{base}:./{path}\n" for path in paths).encode())
    data, position, unchanged = result.stdout, 0, set()
    contract = lambda text: re.sub(r"^## Checklist[ \t]*\n.*?(?=^## |\Z)", "", text, count=1, flags=re.M | re.S)
    for path in paths:
        end = data.find(b"\n", position)
        header = data[position:end].split()
        position = end + 1
        if len(header) != 3 or header[1] != b"blob":
            continue
        size = int(header[2])
        if contract(data[position:position + size].decode("utf-8", "replace")) == contract(read_text(project / path)):
            unchanged.add(path)
        position += size + 1
    return changed - unchanged


def project_files(project: Path, include=None):
    # Git is preferable because it honors project-specific generated/build ignores.
    try:
        candidates = sorted(path_list(git(project, "ls-files", "--cached", "--others", "--exclude-standard", "-z", "--", ".")))
    except (OSError, ValueError):
        candidates = []
        for directory, dirs, names in os.walk(project):
            dirs[:] = sorted(name for name in dirs if name not in SKIP_DIRS and not name.startswith("."))
            candidates.extend((Path(directory) / name).relative_to(project).as_posix() for name in sorted(names))
    for relative in candidates:
        parts = Path(relative).parts
        if not parts or any(part in SKIP_DIRS for part in parts) or relative == EVIDENCE:
            continue
        if relative.startswith("spec/") and relative != INDEX:
            continue
        file = Path(relative)
        if file.suffix not in FINGERPRINT_SUFFIXES and file.name not in {"Makefile", "Dockerfile"} and not (include and include(relative)):
            continue
        path = confined(project, relative)
        if path.is_file() and not (project / relative).is_symlink():
            yield relative, path


def fingerprint(project: Path) -> str:
    hasher = hashlib.sha256()
    for relative, file in sorted(project_files(project)):
        hasher.update(relative.encode("utf-8") + b"\0" + bytes.fromhex(digest(file.read_bytes())))
    return hasher.hexdigest()


class Report:
    def __init__(self, catalog: dict):
        self.catalog = catalog
        self.rules = {rule["id"]: rule for rule in catalog["rules"]}
        self.diagnostics: list[dict] = []
        self.applied: set[str] = set()
        self.unverified: set[str] = set()
        self.review: set[str] = set()
        self.analyzed_tasks = 0
        self.not_applicable: set[str] = set()
        self.review_results: dict = {}
        self.review_pending_tasks: set[str] = set()

    def check(self, *rules: str):
        self.applied.update(rules)

    def issue(self, code: str, message: str, *, file: str | None = None, line: int | None = None,
              task: dict | None = None, service: dict | None = None, severity: str | None = None) -> dict:
        rule = self.rules[code]
        diagnostic = {"code": code, "severity": severity or rule["severity"], "message": message,
                      "remediation": rule["remediation"]}
        if file:
            diagnostic["file"] = file
        if line:
            diagnostic["line"] = line
        if task:
            diagnostic.update(task=task["path"], taskId=task["id"], function=task["name"], uses=[{key: use[key] for key in ("service", "pipeline", "stream") if key in use} for use in task.get("uses") or []])
        if service:
            diagnostic["service"] = service["name"]
        self.diagnostics.append(diagnostic)
        self.applied.add(code)
        return diagnostic

    def results(self) -> list[dict]:
        violations = {item["code"] for item in self.diagnostics if item["severity"] in {"error", "warning"}}
        results = []
        for rule in self.catalog["rules"]:
            code = rule["id"]
            if code in violations:
                status = "violation"
            elif code in self.review_results:
                status = self.review_results[code]["status"]
            elif code in self.unverified:
                status = "unverified"
            elif code in self.not_applicable:
                status = "not_applicable"
            elif rule["verificationMode"] == "review" or code in self.review or (rule["verificationMode"] == "partial" and code in self.applied):
                status = "review_required"
            elif code in self.applied:
                status = "passed"
            else:
                status = "not_applicable"
            results.append({"code": code, "title": rule["title"], "status": status, "check": rule["check"],
                            "coverageIncomplete": code in self.unverified or status == "unverified",
                            "requirement": rule["requirement"], "remediation": rule["remediation"],
                            "verificationMode": rule["verificationMode"], "coverage": rule["coverage"],
                            **({"review": self.review_results[code]} if code in self.review_results else {})})
        return results


def integrity_manifest(project: Path) -> dict:
    manifest = read_json(confined(project, INTEGRITY))
    if manifest.get("schemaVersion") != "1.0" or not isinstance(manifest.get("files"), dict):
        raise ValueError(f"Unsupported integrity manifest: {INTEGRITY}")
    return manifest


def file_digest(path: Path) -> str | None:
    return digest(path.read_bytes()) if path.is_file() else None


def merge_hook_fingerprints(project: Path) -> dict:
    return {name: file_digest(confined(project, name)) for name in
            (MERGE_FILE_HOOK, MERGE_POST_HOOK, MERGE_POST_MANAGED)}


def post_managed_paths(project: Path) -> set[str]:
    paths = set()
    for line in read_text(confined(project, MERGE_POST_MANAGED)).splitlines():
        relative = line.strip()
        if not relative or relative.startswith("#"):
            continue
        if Path(relative).is_absolute() or relative != Path(relative).as_posix() or ".." in Path(relative).parts:
            raise ValueError(f"Invalid post-merge managed path: {relative}")
        confined(project, relative)
        paths.add(relative)
    return paths


def snapshot_merge_integrity(project: Path, incoming: Path) -> dict:
    manifest = integrity_manifest(incoming)
    if "hookOutputs" in manifest:
        raise ValueError("An incoming generator archive must contain pristine integrity evidence")
    for relative, expected in manifest["files"].items():
        if file_digest(confined(incoming, relative)) != expected:
            raise ValueError(f"Incoming generated content disagrees with integrity manifest: {relative}")
    return {"files": manifest["files"], "hooks": merge_hook_fingerprints(project),
            "postManaged": sorted(post_managed_paths(project))}


def prepare_merge_integrity(project: Path, incoming: Path, decisions: Path, outputs: Path, approvals: Path, snapshot: Path) -> dict:
    """Record selected bytes before installation. Only explicit hook actions
    can replace a generated digest; ordinary preservation is not approval."""
    before = read_json(snapshot)
    if snapshot_merge_integrity(project, incoming) != before:
        raise ValueError("Incoming integrity or merge hook configuration changed during file-hook resolution")
    selected = {}
    for relative, expected in sorted(before["files"].items()):
        action = read_text(confined(decisions, relative)).strip()
        approval = read_text(confined(approvals, relative)).strip()
        entry = {"generated": expected, "selected": expected}
        if approval == "12" and action in {"MRG", "ADD_HOOK"}:
            actual = file_digest(confined(outputs, relative))
            if actual is None:
                raise ValueError(f"Missing selected merge hook output: {relative}")
            entry["selected"] = actual
            entry["fileHook"] = "transform"
        elif approval == "10" and action == "SKP":
            actual = file_digest(confined(project, relative))
            if actual is not None:
                entry["selected"] = actual
                entry["fileHook"] = "preserve"
        selected[relative] = entry
    return {**before, "selected": selected}


def capture_merge_post_inputs(project: Path, plan: dict) -> dict:
    # A preserved file may already have drifted before the post hook starts.
    # Do not let a declaration alone bless that earlier, unrelated change.
    inputs = {relative: file_digest(confined(project, relative)) for relative in plan["postManaged"]
              if relative in plan["selected"]}
    return {**plan, "postInputs": inputs}


def record_merge_integrity(project: Path, plan: dict, post_ran: bool):
    """Called only after successful merge and self-update. Never rehash an
    arbitrary working tree: a post-hook result requires exact declaration."""
    manifest = integrity_manifest(project)
    if manifest["files"] != plan["files"] or "hookOutputs" in manifest:
        raise ValueError("Installed generator integrity manifest differs from incoming manifest")
    current_hooks = merge_hook_fingerprints(project)
    receipt = {}
    for relative, entry in sorted(plan["selected"].items()):
        selected = entry["selected"]
        actual = file_digest(confined(project, relative))
        if actual is None:
            continue
        result = {"generated": entry["generated"]}
        if selected != entry["generated"] and "fileHook" in entry:
            if current_hooks[MERGE_FILE_HOOK] != plan["hooks"][MERGE_FILE_HOOK]:
                raise ValueError("File merge hook changed during merge")
            result["fileHook"] = {"action": entry["fileHook"], "output": selected}
        if actual != selected and post_ran and plan.get("postInputs", {}).get(relative) == selected:
            if any(current_hooks[name] != plan["hooks"][name] for name in (MERGE_POST_HOOK, MERGE_POST_MANAGED)):
                raise ValueError("Post-merge hook or managed output declaration changed during merge")
            result["postHook"] = {"input": selected, "output": actual}
            selected = actual
        # Undeclared differences are deliberately not adopted. If an earlier
        # approved transformation exists, its expected output still applies.
        if "fileHook" in result or "postHook" in result:
            receipt[relative] = result
    if not receipt:
        return
    manifest["hookOutputs"] = {"schemaVersion": "1.0", "hooks": plan["hooks"], "files": receipt}
    path = confined(project, INTEGRITY)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as output:
        json.dump(manifest, output, ensure_ascii=False, indent=2)
        output.write("\n")
        temporary = Path(output.name)
    try:
        temporary.chmod(path.stat().st_mode & 0o777)
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def applied_integrity(project: Path, manifest: dict) -> dict:
    """Verify the complete receipt chain and the exact hook/allowlist that
    authorized each output. A stale receipt does not waive an integrity check."""
    expected = manifest["files"].copy()
    receipts = manifest.get("hookOutputs")
    if receipts is None:
        return expected
    if not isinstance(receipts, dict) or receipts.get("schemaVersion") != "1.0" or not isinstance(receipts.get("files"), dict) or not isinstance(receipts.get("hooks"), dict):
        raise ValueError("Invalid merge integrity receipt")
    current = merge_hook_fingerprints(project)
    declared = post_managed_paths(project)
    for relative, entry in receipts["files"].items():
        if relative not in expected or not isinstance(entry, dict) or entry.get("generated") != expected[relative]:
            raise ValueError(f"Invalid merge integrity source: {relative}")
        value = expected[relative]
        file_hook = entry.get("fileHook")
        post_hook = entry.get("postHook")
        if file_hook is not None:
            if not isinstance(file_hook, dict) or file_hook.get("action") not in {"preserve", "transform"} or not re.fullmatch(r"[a-f0-9]{64}", str(file_hook.get("output"))):
                raise ValueError(f"Invalid file-hook integrity receipt: {relative}")
            if current[MERGE_FILE_HOOK] is None or receipts["hooks"].get(MERGE_FILE_HOOK) != current[MERGE_FILE_HOOK]:
                continue
            value = file_hook["output"]
        if post_hook is not None:
            if not isinstance(post_hook, dict) or post_hook.get("input") != value or not re.fullmatch(r"[a-f0-9]{64}", str(post_hook.get("output"))):
                raise ValueError(f"Invalid post-hook integrity receipt: {relative}")
            if relative not in declared or any(current[name] is None or receipts["hooks"].get(name) != current[name] for name in (MERGE_POST_HOOK, MERGE_POST_MANAGED)):
                expected[relative] = value
                continue
            value = post_hook["output"]
        expected[relative] = value
    return expected


def check_integrity(project: Path, report: Report):
    report.check("SA-GENERATED-001")
    manifest = integrity_manifest(project)
    for relative, expected in sorted(applied_integrity(project, manifest).items()):
        path = confined(project, relative)
        source = path.suffix in CODE_SUFFIXES and not relative.startswith("scripts/")
        if source:
            report.check("SA-GENERATED-002")
        if not path.is_file():
            report.issue("SA-GENERATED-001", "Generator-owned file is missing", file=relative)
        elif digest(path.read_bytes()) != expected:
            code = "SA-GENERATED-002" if source else "SA-GENERATED-001"
            report.issue(code, "Generator-owned file differs from its generated content", file=relative)


def graph_reachability(service: dict) -> dict[str, set[str]]:
    adjacency = defaultdict(set)
    for stream in service.get("streams") or []:
        for source in stream.get("sources") or []:
            adjacency[source].add(stream["key"])
    return adjacency


def descendants(adjacency: dict, start: str) -> set[str]:
    visited = set()
    pending = [start]
    while pending:
        current = pending.pop()
        if current not in visited:
            visited.add(current)
            pending.extend(adjacency.get(current, ()))
    return visited


def check_graph(index: dict, report: Report) -> set[tuple[str, str]]:
    workflow_nodes = set()
    workflow_entries = {(use["service"], use["stream"]) for task in index["tasks"]
                        if task.get("executionDomain", "").lower() == "workflow" for use in task.get("uses") or []}
    for service in index["services"]:
        streams = {stream["key"]: stream for stream in service.get("streams") or []}
        adjacency = graph_reachability(service)
        entries = [stream for stream in streams.values() if stream["operator"].lower() in {"input", "substream", "transaction"}]
        if entries:
            report.check("SA-GRAPH-001")
        by_pipeline = defaultdict(list)
        for entry in entries:
            domain = (service["key"], entry["key"])
            if domain in workflow_entries:
                workflow_nodes.update((service["key"], node) for node in descendants(adjacency, entry["key"]))
            if not entry.get("pipeline"):
                report.issue("SA-GRAPH-001", f'Entry {entry["name"]} has no named pipeline', service=service)
            else:
                by_pipeline[entry["pipeline"]].append(entry)
        for pipeline, group in by_pipeline.items():
            if len(group) < 2:
                continue
            reach = [descendants(adjacency, entry["key"]) for entry in group]
            separate_entries = set()
            # Intentional modeled business joins are legitimate. An independent
            # pair without a shared explicit join must own separate pipelines.
            for i, first in enumerate(group):
                for j in range(i + 1, len(group)):
                    second = group[j]
                    common = reach[i] & reach[j]
                    joins = {node for node in common if streams.get(node, {}).get("operator", "").lower() in {"join", "multijoin"}}
                    if joins and all(node in joins or any(node in descendants(adjacency, join) for join in joins) for node in common):
                        continue
                    if common:
                        report.issue("SA-GRAPH-001", f'Independent entries {first["name"]} and {second["name"]} share processing nodes in pipeline {pipeline}', service=service)
                    else:
                        separate_entries.update((first["name"], second["name"]))
            if separate_entries:
                report.issue("SA-GRAPH-001", f'Distinct entry paths in pipeline {pipeline}: {", ".join(sorted(separate_entries))}; review separate handler ownership', service=service, severity="warning")
    return workflow_nodes


def section(document: str, heading: str) -> str:
    match = re.search(rf"^## {re.escape(heading)}\s*$\n(.*?)(?=^## |\Z)", document, re.M | re.S)
    return match.group(1).strip() if match else ""


CALL_EXAMPLE = "Call example"
CODE_BLOCK = re.compile(r"^```[^\n]*\n(.*?)^```[ \t]*$", re.M | re.S)
HTTP_TARGET = re.compile(r"https?://[^/\s'\"]+(/[^\s'\"?]*)?")
GRPC_TARGET = re.compile(r"[\w.]+\.\w+/\w+(?=['\"\s]|$)")


def call_command(example: str) -> str:
    blocks = CODE_BLOCK.findall(example)
    return re.sub(r"\\\n\s*", " ", blocks[0]).strip() if blocks else ""


def call_example_problem(task: dict, document: str) -> str | None:
    """What is missing in the call example of an HTTP or gRPC Input.

    The checker cannot prove that the call was made. It verifies that the
    command calls the modeled endpoint and that a response is recorded.
    """
    expected = call_command(section(task.get("document", ""), CALL_EXAMPLE))
    if not expected:
        return None
    blocks = CODE_BLOCK.findall(section(document, CALL_EXAMPLE))
    command = call_command(section(document, CALL_EXAMPLE))
    if not command:
        return "the call example is missing"
    if "TODO_REQUEST" in command:
        return "the call example has no request"
    if expected.startswith("grpcurl"):
        method = GRPC_TARGET.search(expected.rsplit(maxsplit=1)[-1])
        called = command.startswith("grpcurl ") and method is not None and method.group(0) in GRPC_TARGET.findall(command)
    else:
        path = HTTP_TARGET.search(expected).group(1) or "/"
        pattern = "".join("[^/{}]+" if part.startswith("{") else re.escape(part) for part in re.split(r"(\{[^}]*\})", path))
        called = command.startswith("curl ") and any(re.fullmatch(pattern, found or "/") for found in HTTP_TARGET.findall(command))
    if not called:
        return "the call example does not call the endpoint of this task"
    if len(blocks) < 2 or not blocks[1].strip() or "TODO_RESPONSE" in blocks[1]:
        return "the call example has no recorded response"
    return None


def merge_call_example(document: str, baseline: str, fresh: str) -> tuple[str, str | None]:
    """Take the completed example out of the text merge and return what to put back.

    When the generated address or route changes, the request is kept, but the
    recorded response belongs to the previous endpoint and must be replaced.
    """
    current, old, new = (section(text, CALL_EXAMPLE) for text in (document, baseline, fresh))
    if not (current and old and new) or current == old:
        return document, None
    neutral = document.replace(current, old, 1)
    if old == new:
        return neutral, current
    blocks = CODE_BLOCK.findall(current)
    request = re.search(r"(?<=-d )('[^']*'|\"(?:\\.|[^\"\\])*\")", call_command(current)) if blocks else None
    if request and "-d 'TODO_REQUEST'" in new:
        return neutral, new.replace("'TODO_REQUEST'", request.group(1), 1)
    return neutral, new


def normalize_task_layout(document: str) -> str:
    normalized = TASK_HEADING.sub(lambda match: f"# Task: `{match.group(1)}`", stable_document(document), count=1)
    return update_checklist(normalized, lambda match: "- [ ] Append to `spec/progress.md`: `SA_TASK_PROGRESS_ENTRY`" if match.group(2).startswith("Append to `spec/progress.md`") else match.group(0))


def restore_task_layout(document: str, template: str) -> str:
    heading = TASK_HEADING.search(template)
    if heading:
        document = TASK_HEADING.sub(lambda _: heading.group(0), document, count=1)
    append = next((item for _, item in CHECKBOX.findall(section(template, "Checklist")) if item.startswith("Append to `spec/progress.md`")), None)
    if append:
        document = update_checklist(document, lambda match: "- [ ] " + append if match.group(2).startswith("Append to `spec/progress.md`") else match.group(0))
    return document


def split_appended_text(document: str, baseline: str) -> tuple[str, str]:
    """Separate what a user wrote after the last generated line.

    A text merge treats that text and a generated line added near the end of the
    checklist as one conflicting change, even when only a final newline differs.
    """
    generated = normalize_task_layout(baseline).rstrip().splitlines()
    if not generated:
        return document, ""
    remaining = generated.count(generated[-1])
    lines = document.splitlines(keepends=True)
    for index, line in enumerate(normalize_task_layout(document).splitlines()):
        remaining -= line == generated[-1]
        if not remaining:
            return "".join(lines[:index + 1]).rstrip("\n"), "".join(lines[index + 1:])
    return document, ""


def merge_task_text(current: str, base: str, incoming: str) -> str | None:
    """Three-way merge; None means a conflict. Git is needed only when both sides changed."""
    if incoming in (base, current):
        return current
    if current == base:
        return incoming
    with tempfile.TemporaryDirectory(prefix="sa-spec-merge-") as temporary:
        paths = [Path(temporary) / name for name in ("current", "base", "incoming")]
        for path, content in zip(paths, (current, base, incoming)):
            path.write_text(content, encoding="utf-8")
        result = subprocess.run(["git", "merge-file", "--stdout", *map(str, paths)], capture_output=True, text=True, check=False)
        return None if result.returncode else result.stdout


def code_digest(data: bytes) -> str:
    """Digest that survives reformatting. The generator computes the same value."""
    return digest(re.sub(rb"[ \t\r\n,]+", b"", data))


def implementation_digest(project: Path, task: dict) -> str | None:
    relative = task.get("implementation")
    path = confined(project, relative) if relative else None
    return code_digest(path.read_bytes()) if path and path.is_file() else None


def read_baseline(project: Path) -> dict | None:
    """Code that needs no completed task: generated stubs that nobody has changed
    and functions that existed before the project tracked completion."""
    path = confined(project, BASELINE)
    if not path.is_file():
        return None
    baseline = read_json(path)
    if baseline.get("schemaVersion") != "1.0" or not isinstance(baseline.get("tasks"), dict):
        raise ValueError(f"Unsupported task baseline: {BASELINE}")
    return baseline["tasks"]


def write_json(path: Path, value: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def prepare_task_baseline(project: Path, incoming: Path, index: dict) -> list[str]:
    """Carry the baseline over a merge. A changed function never returns to it."""
    generated = read_baseline(incoming)
    if generated is None:
        return []
    installed = read_baseline(project)
    evidence = read_evidence(project)
    progress = completed(read_text(confined(project, PROGRESS)))
    result = {}
    for task in index["tasks"]:
        current = implementation_digest(project, task)
        fresh = generated.get(task["id"])
        if current is None:
            if fresh:
                result[task["id"]] = fresh
        elif installed is not None:
            entry = installed.get(task["id"])
            if entry and entry.get("sha256") == current:
                result[task["id"]] = entry
            elif fresh and fresh["sha256"] == current:
                result[task["id"]] = fresh
        elif progress_identity(task) not in progress or task["id"] not in evidence["tasks"]:
            untouched = fresh and fresh["sha256"] == current and progress_identity(task) not in progress
            result[task["id"]] = {"sha256": current, "state": "generated" if untouched else "existing"}
    write_json(confined(incoming, BASELINE), {"schemaVersion": "1.0", "tasks": result})
    prepared = [BASELINE]
    # Evidence recorded before this version does not name the code it covers.
    if installed is None and evidence["tasks"]:
        for task in index["tasks"]:
            receipt = evidence["tasks"].get(task["id"])
            current = implementation_digest(project, task)
            if isinstance(receipt, dict) and current:
                receipt.setdefault("implementationFingerprint", current)
        write_json(confined(incoming, EVIDENCE), evidence)
        prepared.append(EVIDENCE)
    return prepared


def refresh_task_baseline(project: Path):
    """Formatters and hooks of the merge may have changed the code it installed."""
    baseline = read_baseline(project)
    if not baseline:
        return
    tasks = {task["id"]: task for task in read_json(confined(project, INDEX))["tasks"]}
    result = {}
    for identifier, entry in baseline.items():
        current = implementation_digest(project, tasks[identifier]) if identifier in tasks else None
        if current:
            result[identifier] = {**entry, "sha256": current}
    if result != baseline:
        write_json(confined(project, BASELINE), {"schemaVersion": "1.0", "tasks": result})


def prepare_spec_merge(project: Path, incoming: Path):
    """Merge task checklists by identity in the extracted archive before installation.

    Previous generated document text is the merge base. For a legacy installation
    without that base, preserve the existing document and require explicit review
    of any changed contract rather than discarding user edits.
    """
    new_index = read_json(confined(incoming, INDEX))
    old_index_path = confined(project, INDEX)
    old_tasks = read_json(old_index_path).get("tasks", []) if old_index_path.is_file() else []
    old_by_id = {task["id"]: task for task in old_tasks}
    legacy = {}
    for path in sorted((project / "spec").rglob("task*.md")):
        if not path.resolve().is_relative_to(project):
            continue
        document = path.read_text(encoding="utf-8")
        heading = TASK_HEADING.search(document)
        language = task_fields(document).get("Language")
        if heading and language:
            owner = path.relative_to(project / "spec").parts[0]
            identity = (owner, heading.group(1), language, task_fields(document).get("File"))
            legacy.setdefault(identity, []).append((path, document))
    moved_progress = {}
    for task in new_index["tasks"]:
        destination = confined(incoming, task["path"])
        fresh = destination.read_text(encoding="utf-8")
        previous = old_by_id.get(task["id"])
        old_path = confined(project, previous["path"]) if previous else None
        old_document = old_path.read_text(encoding="utf-8") if old_path and old_path.is_file() else ""
        if old_document and (not TASK_HEADING.search(old_document) or TASK_HEADING.search(old_document).group(1) != task["name"] or task_fields(old_document).get("Language") != task["language"]):
            old_document = ""
        if old_document and task_fields(old_document).get("File") != task.get("implementation"):
            # A renamed implementation can still be resolved through its stable task receipt.
            if previous.get("implementation") != task_fields(old_document).get("File"):
                old_document = ""
        if not old_document:
            matches = legacy.get((*progress_identity(task), task.get("implementation")), [])
            if len(matches) > 1:
                raise ValueError(f"Multiple existing task documents match {task['path']}; reconcile them before generation")
            if matches:
                old_path, old_document = matches[0]
        print(task["path"])
        if not old_document:
            continue
        baseline = previous.get("document") if previous else None
        if len(Path(task["path"]).parts) > 3:
            old_document = old_document.replace("](../rules.md)", "](../../rules.md)")
            if baseline:
                baseline = baseline.replace("](../rules.md)", "](../../rules.md)")
        old_unchecked = stable_document(old_document)
        example, appended = None, ""
        if baseline:
            old_document, example = merge_call_example(old_document, baseline, fresh)
            generated, appended = split_appended_text(old_document, baseline)
            merged = merge_task_text(*(normalize_task_layout(text).rstrip() for text in (generated, baseline, fresh)))
            if merged is None:
                raise ValueError(f"Task {task['path']} has overlapping changes in the generated and user-edited specification; reconcile the old task before merging")
            merged = restore_task_layout(merged, fresh)
        else:
            merged = restore_task_layout(old_unchecked, fresh)
        checked = {item for status, item in CHECKBOX.findall(section(old_document, "Checklist")) if status.lower() == "x"}
        append_checked = any(item.startswith("Append to `spec/progress.md`") for item in checked)
        merged = update_checklist(merged, lambda match: "- [x] " + match.group(2)
                                  if match.group(2) in checked or
                                  (append_checked and match.group(2).startswith("Append to `spec/progress.md`"))
                                  else match.group(0))
        if example:
            merged = merged.replace(section(merged, CALL_EXAMPLE), example, 1)
        if appended.strip():
            merged = merged.rstrip() + "\n" + appended
        destination.write_text(merged, encoding="utf-8")
        old_relative = old_path.relative_to(project / "spec").as_posix()
        new_relative = task["path"].removeprefix("spec/")
        if old_relative != new_relative:
            moved_progress[(old_relative, task["name"], task["language"])] = new_relative

    for relative in prepare_task_baseline(project, incoming, new_index):
        print(relative)

    progress_path = confined(project, PROGRESS)
    if progress_path.is_file():
        progress = progress_path.read_text(encoding="utf-8")
        migrated = COMPLETE.sub(lambda match: match.group(0).replace(match.group(1), moved_progress.get(match.groups(), match.group(1)), 1), progress)
        for old_example in ("owner/taskN.md", "owner/pipeline/task-FunctionName.md"):
            migrated = migrated.replace(
                f"{old_example} — FunctionName — Language — done",
                "<task path relative to spec> — FunctionName — Language — done",
            )
        migrated = migrated.replace(
            "**Every task uses its language-qualified completion line:**",
            "**Every task uses its language-qualified completion line.** The path is the actual generated filename, including its function package when present:",
        )
        if migrated != progress:
            confined(incoming, PROGRESS).write_text(migrated, encoding="utf-8")
            print(PROGRESS)


def task_document(project: Path, task: dict, report: Report) -> str | None:
    relative = task["path"]
    document = read_text(confined(project, relative))
    report.check("SA-TASK-001")
    header = TASK_HEADING.search(document)
    fields = task_fields(document)
    if not header or header.group(1) != task["name"] or fields.get("Language") != task["language"]:
        report.issue("SA-TASK-001", "Task does not match the generated business-function identity", file=relative, task=task)
        return None
    if task.get("implementation") != fields.get("File") or task.get("test") != fields.get("Test"):
        report.issue("SA-TASK-001", "Task implementation or test path differs from the generated receipt", file=relative, task=task)
        return None
    baseline = task.get("document", "")
    if baseline and any(section(document, name) != section(baseline, name) for name in ("Behaviour", "External contract", "Stream types")):
        report.issue("SA-TASK-001", "Task behaviour or type/transport contract differs from the generated specification", file=relative, task=task)
        return None
    actual_commands = [match.group(1) for _, item in CHECKBOX.findall(section(document, "Checklist")) if (match := RUN.match(item))]
    if actual_commands != task.get("commands", []):
        report.issue("SA-TASK-001", "Task verification commands differ from the generated contract", file=relative, task=task)
        return None
    if any(command not in VERIFICATION_COMMANDS for command in actual_commands):
        report.issue("SA-ANALYSIS-001", "Task contains an unsupported verification command", file=relative, task=task)
        return None
    return document


def read_evidence(project: Path) -> dict:
    path = confined(project, EVIDENCE)
    if not path.is_file():
        return {"schemaVersion": "1.0", "tasks": {}}
    evidence = read_json(path)
    if evidence.get("schemaVersion") != "1.0" or not isinstance(evidence.get("tasks"), dict):
        raise ValueError(f"Unsupported verification evidence: {EVIDENCE}")
    return evidence


def valid_evidence(task: dict, document: str, receipt: dict | None, revision: str) -> bool:
    if not isinstance(receipt, dict):
        return False
    commands = {tuple(VERIFICATION_COMMANDS[command]) for command in task.get("commands", [])}
    results = {tuple(item.get("argv", [])) for item in receipt.get("results", []) if item.get("exitCode") == 0}
    return (receipt.get("sourceFingerprint") == revision and receipt.get("taskFingerprint") == digest(stable_document(document).encode())
            and receipt.get("commands") == task.get("commands", []) and commands <= results and bool(commands))


def manual_checklist(document: str) -> list[str]:
    return [item for checked, item in CHECKBOX.findall(section(document, "Checklist"))
            if checked == " " and not RUN.match(item) and not item.startswith("Append to `spec/progress.md`")]


def tasks_for_changes(project: Path, index: dict, changed: set[str]):
    direct = set()
    exact = {path for task in index["tasks"] for path in (task.get("implementation"), task.get("test"), task["path"]) if path}
    for task in index["tasks"]:
        if changed & {task.get("implementation"), task.get("test"), task["path"]}:
            direct.add(task["id"])
    # Generator-owned support code (for example architecture_review.py) is
    # governed by the integrity checks, even without "generated" in its name.
    # Do not mistake its regeneration for a change to shared business code.
    generated = set(integrity_manifest(project)["files"])
    shared = {path for path in changed - exact - generated if Path(path).suffix in CODE_SUFFIXES and "generated" not in Path(path).name}
    return direct, shared


def has_placeholder(source: str, name: str) -> bool:
    name = re.escape(name)
    return "TODO: Need to be implemented" in source or re.search(
        r"(?:NotImplementedError|unimplemented!|todo!|logic_error|new Error)\W.{0,80}?"
        rf"(?:Implement {name}\b|\b{name} is not implemented)", source, re.S) is not None


def task_states(project: Path, index: dict) -> dict[str, str]:
    """State of every task by its code, independent of Git:

    closed      recorded, and the function has not changed since;
    changed     recorded, but the function changed afterwards;
    unfinished  the function is written and its task is not recorded;
    started     the function was changed but still has the generated TODO;
    todo        the generated stub is untouched;
    existing    the function is older than the tracking of completion.
    """
    baseline = read_baseline(project)
    evidence = read_evidence(project)["tasks"]
    text = read_text(confined(project, PROGRESS))
    progress, paths = completed(text), {path for path, _, _ in COMPLETE.findall(text)}
    identities = Counter(progress_identity(task) for task in index["tasks"])
    states = {}
    for task in index["tasks"]:
        identity = progress_identity(task)
        recorded = identity in progress and (identities[identity] == 1 or task["path"].removeprefix("spec/") in paths)
        receipt = evidence.get(task["id"])
        current = implementation_digest(project, task)
        if recorded and isinstance(receipt, dict):
            states[task["id"]] = "closed" if receipt.get("implementationFingerprint") in {None, current} else "changed"
            continue
        if current is None:
            states[task["id"]] = "closed" if recorded else "todo"
            continue
        entry = (baseline or {}).get(task["id"])
        placeholder = has_placeholder(read_text(confined(project, task["implementation"])), task["name"])
        if entry and entry.get("sha256") == current:
            if entry.get("state") == "existing" and (recorded or not placeholder):
                states[task["id"]] = "existing"
            else:
                # A stub may be complete as generated, but not without evidence.
                states[task["id"]] = "unfinished" if recorded else "todo"
        elif placeholder:
            states[task["id"]] = "started"
        else:
            # A project without a baseline cannot tell a stub from written code.
            states[task["id"]] = "existing" if baseline is None else "unfinished"
    return states


def next_task(index: dict, states: dict[str, str], owner: str | None = None) -> dict | None:
    tasks = [task for task in index["tasks"] if owner is None or task["owner"] == owner]
    # Finish what is begun before starting the next function.
    for group in ({"unfinished", "changed", "started"}, {"todo"}):
        for task in tasks:
            if states[task["id"]] in group:
                return task
    return None


NEXT_REASON = {"unfinished": "written, but not completed with the checks", "changed": "changed after it was completed",
               "started": "begun, but the generated TODO is still there", "todo": "not implemented yet"}


def next_task_view(project: Path, index: dict, queue, owner: str | None) -> dict:
    if owner and owner not in {task["owner"] for task in index["tasks"]}:
        raise ValueError(f"No tasks belong to {owner}; services: {', '.join(sorted({task['owner'] for task in index['tasks']}))}")
    states = task_states(project, index)
    selected = [states[task["id"]] for task in index["tasks"] if owner is None or task["owner"] == owner]
    result = {"counts": {"total": len(selected), **dict(sorted(Counter(selected).items()))}, "task": None}
    task = next_task(index, states, owner)
    if task:
        state = states[task["id"]]
        units = [] if state == "todo" else queue.units(task=task["id"])
        open_units = [unit for unit in units if unit["state"] in {"unanswered", "stale", "blocked"}]
        result["task"] = {"id": task["id"], "name": task["name"], "path": task["path"], "implementation": task.get("implementation"),
                          "test": task.get("test"), "state": state, "reason": NEXT_REASON[state],
                          "document": read_text(confined(project, task["path"])), "openQuestions": len(open_units),
                          "openRules": sorted({unit["rule"] for unit in open_units}),
                          "complete": f"make architecture-check ARCHITECTURE_CHECK_ARGS=\"--verify-task {task['path']}\""}
    return result


def print_next_task(result: dict):
    counts, task = result["counts"], result["task"]
    if task:
        print(f'{task["path"]} — {task["reason"]}\n')
        print(task["document"].strip() + "\n")
        if task["openQuestions"]:
            print(f'Open review questions: {task["openQuestions"]} ({", ".join(task["openRules"])})')
        print(f'When the function, its tests and the checklist are done, complete the task before the next one:\n  {task["complete"]}\n')
    else:
        print("No open tasks.")
    print(f'Completed: {counts.get("closed", 0)} of {counts["total"]}')
    if counts.get("existing"):
        print(f'Written before completion was tracked: {counts["existing"]}. Each needs its task once you change it.')


def function_path(relative: str) -> str:
    """The path that a function has in common with its header and with the test beside it."""
    return str(Path(relative).with_suffix("")).removesuffix("_test")


def tasks_for_file(project: Path, index: dict, queue, name: str) -> dict:
    """Tasks of an implementation, test, task or review file with their open review questions."""
    path = confined(project, name)
    if not path.is_file():
        raise ValueError(f"File not found in the project: {name}")
    relative = path.relative_to(project.resolve()).as_posix()
    selected = []
    for task in index["tasks"]:
        document = Path(task["path"])
        review = document.with_name(document.name.replace("task-", "review-", 1)).as_posix()
        implementation = task.get("implementation")
        if (relative in {implementation, task.get("test"), task["path"], review}
                or implementation and Path(relative).suffix in CODE_SUFFIXES
                and function_path(relative) == function_path(implementation)):
            selected.append((task, review))
    units = queue.units(review_tasks={task["id"] for task, _ in selected}) if selected else []
    result = []
    for task, review in selected:
        states = {state: sorted({unit["rule"] for unit in units if task["id"] in unit["tasks"] and unit["state"] in names})
                  for state, names in (("open", {"unanswered", "stale", "blocked"}), ("findings", {"finding", "not_found"}))}
        count = sum(task["id"] in unit["tasks"] and unit["state"] in {"unanswered", "stale", "blocked"} for unit in units)
        result.append({"id": task["id"], "name": task["name"], "path": task["path"],
                       "implementation": task.get("implementation"), "review": review,
                       "reviewExists": (project / review).is_file(), "openQuestions": count,
                       "openRules": states["open"], "findingRules": states["findings"]})
    return {"file": relative, "tasks": result}


def print_file_tasks(result: dict):
    if not result["tasks"]:
        print(f'{result["file"]}: no task describes this file')
        return
    print(result["file"])
    for task in result["tasks"]:
        rules = f' ({", ".join(task["openRules"])})' if task["openRules"] else ""
        print(f'  {task["name"]}')
        print(f'    Task:           {task["path"]}')
        print(f'    Review:         {task["review"]}{"" if task["reviewExists"] else " (no answers yet)"}')
        print(f'    Open questions: {task["openQuestions"]}{rules}')
        if task["findingRules"]:
            print(f'    Findings:       {", ".join(task["findingRules"])}')


def check_shared_impact(index: dict, report: Report, shared: set[str], verified_tasks: set[str]):
    if not shared:
        return
    report.check("SA-TASK-004")
    tasks = index["tasks"]
    services = {service["key"]: service for service in index["services"]}
    tasks_by_service = defaultdict(list)
    for task in tasks:
        for service_key in {use["service"] for use in task.get("uses") or []}:
            tasks_by_service[service_key].append(task)
    by_service = defaultdict(list)
    for relative in sorted(shared):
        owners = [service for service in services.values() if relative.startswith(service["directory"] + "/")]
        owner = max(owners, key=lambda service: len(service["directory"]), default=None)
        if owner and owner["key"] not in tasks_by_service:
            owner = None
        by_service[owner["key"] if owner else None].append(relative)

    # Project-level shared code can affect any service. Its verification scope
    # already includes every service-level change, so report it only once.
    if None in by_service:
        by_service = {None: sorted(shared)}
    for service_key, files in by_service.items():
        affected = tasks if service_key is None else tasks_by_service[service_key]
        pending = [task["path"] for task in affected if task["id"] not in verified_tasks]
        if pending:
            scope = services.get(service_key)
            message = (f"Shared-code impact requires current verification for {len(pending)} of "
                       f"{len(affected)} potentially affected tasks ({len(files)} changed files)")
            diagnostic = report.issue("SA-TASK-004", message, file=files[0], service=scope)
            diagnostic.update(relatedFiles=files, pendingTasks=sorted(pending))


def check_tasks(project: Path, index: dict, report: Report, changed: set[str], *, all_tasks: bool, require_complete: bool,
                verifying: set[str], base: str | None) -> tuple[dict, dict, dict, str | None]:
    progress = completed(read_text(confined(project, PROGRESS)))
    evidence = read_evidence(project)
    tasks = index["tasks"]
    identities = Counter(progress_identity(task) for task in tasks)
    progress_paths = {path for path, _, _ in COMPLETE.findall(read_text(confined(project, PROGRESS)))}
    known_paths = {task["path"] for task in tasks}
    for path in sorted((project / "spec").rglob("task*.md")):
        relative = path.relative_to(project).as_posix()
        if relative not in known_paths:
            report.issue("SA-TASK-001", "Existing task is absent from the current generated task index; review obsolete task ownership", file=relative, severity="warning")
    direct, shared = tasks_for_changes(project, index, changed)
    documents = {}
    states = task_states(project, index)
    counts = {"total": len(tasks), "closed": 0, "unfinished": 0, "existing": 0, "complete": 0, "recorded": 0, "pending": 0, "stale": 0, "changed": len(direct)}
    revision = None
    verified_tasks = set()
    for task in tasks:
        document = task_document(project, task, report)
        if document is None:
            counts["pending"] += 1
            continue
        documents[task["id"]] = document
        identity = progress_identity(task)
        recorded = identity in progress and (identities[identity] == 1 or task["path"].removeprefix("spec/") in progress_paths)
        if recorded:
            counts["recorded"] += 1
        receipt = evidence["tasks"].get(task["id"])
        if recorded and receipt and revision is None:
            revision = fingerprint(project)
        verified = recorded and revision is not None and valid_evidence(task, document, receipt, revision) and not manual_checklist(document) and call_example_problem(task, document) is None and task["id"] not in report.review_pending_tasks
        if verified:
            counts["complete"] += 1
            verified_tasks.add(task["id"])
        elif recorded:
            counts["stale"] += 1
        else:
            counts["pending"] += 1
        state = states[task["id"]]
        counts["closed"] += state == "closed"
        counts["unfinished"] += state in {"unfinished", "changed", "started"}
        counts["existing"] += state == "existing"
        if task["id"] in verifying:
            continue
        report.check("SA-TASK-002", "SA-TASK-003")
        # Completing the next function must not reopen this one, so evidence for
        # the same function and task text is enough outside a completion audit.
        accepted = verified or (state == "closed" and isinstance(receipt, dict) and "implementationFingerprint" in receipt
                                and receipt.get("taskFingerprint") == digest(stable_document(document).encode())
                                and not manual_checklist(document) and call_example_problem(task, document) is None
                                and task["id"] not in report.review_pending_tasks)
        if require_complete:
            required = not verified
        else:
            required = state in {"unfinished", "changed"} or state == "closed" and task["id"] in direct and not accepted
        if required:
            if not recorded:
                report.issue("SA-TASK-002", "The function is written, but its task is not completed; run make next-task" if state == "unfinished"
                             else "Task has no completion in spec/progress.md", task=task, file=task["path"])
            elif state == "changed":
                report.issue("SA-TASK-003", "The function changed after its task was completed; complete the task again", task=task, file=task["path"])
            else:
                problem = call_example_problem(task, document)
                report.issue("SA-TASK-003", f"Task completion is not accepted: {problem}" if problem else
                             "Task completion lacks current verification evidence or has an open checklist", task=task, file=task["path"])
    report.check("SA-TASK-002", "SA-TASK-003")
    if read_baseline(project) is None:
        report.issue("SA-TASK-002", "The file that tells generated stubs from written functions is missing; restore it from Git", file=BASELINE)
    check_shared_impact(index, report, shared, verified_tasks)
    return documents, evidence, counts, revision


def check_sources(project: Path, index: dict, report: Report, documents: dict, changed: set[str], all_tasks: bool,
                  verifying: set[str], workflow_nodes: set[tuple[str, str]]):
    cache = {}
    parsed = {}
    direct, _ = tasks_for_changes(project, index, changed)
    transports = defaultdict(set)
    for binding in index.get("transports") or []:
        transports[binding["target"]].add(binding["protocol"])
    progress = completed(read_text(confined(project, PROGRESS)))
    for task in index["tasks"]:
        if not all_tasks and task["id"] not in direct | verifying:
            continue
        relative = task.get("implementation")
        if not relative:
            # Runtime-owned metadata tasks have no editable business implementation.
            continue
        path = confined(project, relative)
        if not path.is_file():
            report.issue("SA-MAKER-002", "Generated implementation receipt refers to a missing source file", file=relative, task=task)
            continue
        if task.get("test") and not confined(project, task["test"]).is_file():
            report.issue("SA-TASK-001", "Generated primary test file is missing", file=task["test"], task=task)
        key = (task["target"], relative)
        try:
            if key not in parsed:
                parsed[key] = Syntax(task["target"], path.read_bytes(), parser_for(task["target"], cache))
            syntax = parsed[key]
        except (ImportError, KeyError, ValueError, OSError) as exc:
            report.issue("SA-ANALYSIS-001", f"Cannot parse {task['target']} source: {exc}", file=relative, task=task)
            report.unverified.update({"SA-ANALYSIS-001", "SA-MAKER-001", "SA-MAKER-002", "SA-CONTEXT-001", "SA-CONFIG-001", "SA-TRANSPORT-001"})
            if task["target"] == "golang":
                report.unverified.add("SA-MAKER-007")
            continue
        if syntax.has_unresolved_syntax():
            report.issue("SA-ANALYSIS-001", "Syntax parser did not fully parse this file; use the language compiler to resolve coverage",
                         file=relative, task=task, severity="warning")
            report.unverified.update({"SA-ANALYSIS-001", "SA-MAKER-001", "SA-MAKER-002", "SA-CONTEXT-001", "SA-CONFIG-001", "SA-TRANSPORT-001"})
            if task["target"] == "golang":
                report.unverified.add("SA-MAKER-007")
            continue
        workflow = any((use["service"], use["stream"]) in workflow_nodes for use in task.get("uses") or [])
        completing = task["id"] in verifying or progress_identity(task) in progress
        report.analyzed_tasks += 1
        scan_task(report, task, syntax, transports[task["target"]], workflow, completing)
        if task["target"] == "rust" and "#[cfg(test)]" in task.get("document", "") and not has_rust_inline_test(syntax):
            report.issue("SA-TASK-005", "Task requires an inline Rust test; no test attribute was found in the implementation module",
                         file=relative, task=task, severity="error" if completing else "warning")
        if task["target"] == "rust":
            for node, message in scaffold_test(syntax):
                report.issue("SA-TASK-005", message, file=relative, line=node.start_point.row + 1, task=task,
                             severity="error" if completing else "warning")
        test_path = task.get("test")
        if test_path and confined(project, test_path).is_file():
            test_syntax = Syntax(task["target"], confined(project, test_path).read_bytes(), parser_for(task["target"], cache))
            for node, message in scaffold_test(test_syntax):
                report.issue("SA-TASK-005", message, file=test_path, line=node.start_point.row + 1, task=task,
                             severity="error" if completing else "warning")


def check_tests(project: Path, index: dict, report: Report, changed: set[str]):
    from architecture_review import TestInventory, is_runner
    report.check("SA-TEST-002", "SA-TEST-003")
    existing = defaultdict(list)
    for code, relative, message in TestInventory(project, index["services"], project_files(project, is_runner)).problems():
        if relative in changed:
            report.issue(code, message, file=relative, severity="error")
        else:
            existing[code].append((relative, message))
    # Tests that were already lost are one warning, not a stopped project.
    for code, found in existing.items():
        files = [relative for relative, _ in found]
        diagnostic = report.issue(code, f"{found[0][1]} ({len(files)} existing files, listed with --format json)" if len(files) > 1 else found[0][1], file=files[0])
        diagnostic["relatedFiles"] = files


def verification_commands(tasks: list[dict], documents: dict, integration: bool = False) -> list[tuple[str, ...]]:
    if not tasks:
        raise ValueError("No tasks selected for verification")
    commands = set()
    for task in tasks:
        if documents.get(task["id"]) is None or not task.get("commands"):
            raise ValueError(f"Task has no valid generated verification commands: {task['path']}")
        commands.update(VERIFICATION_COMMANDS[command] for command in task["commands"])
    if integration:
        commands.add(VERIFICATION_COMMANDS["make integration-test"])
    return sorted(commands)


def record_verification(project: Path, report: Report, tasks: list[dict], documents: dict, evidence: dict, revision: str,
                        integration: bool = False) -> bool:
    commands = verification_commands(tasks, documents, integration)
    report.check("SA-TASK-002", "SA-TASK-003")
    if fingerprint(project) != revision:
        report.issue("SA-TASK-003", "Source files changed during verification; rerun verification after stopping code changes")
        return False
    # The generated launcher invokes these Make targets and calls this phase
    # only when they succeed. Evidence is not cryptographic attestation.
    results = [{"argv": list(command), "exitCode": 0} for command in commands]
    progress_path = confined(project, PROGRESS)
    progress = read_text(progress_path)
    identities = Counter(progress_identity(task) for task in read_json(confined(project, INDEX))["tasks"])
    all_done = True
    for task in tasks:
        path = confined(project, task["path"])
        document = documents[task["id"]]
        if path.read_text(encoding="utf-8") != document:
            report.issue("SA-TASK-003", "Task checklist changed during verification", file=task["path"], task=task)
            all_done = False
            continue
        evidence["tasks"][task["id"]] = {"sourceFingerprint": revision,
            "taskFingerprint": digest(stable_document(document).encode()), "commands": task["commands"], "results": results}
        implementation = implementation_digest(project, task)
        if implementation:
            evidence["tasks"][task["id"]]["implementationFingerprint"] = implementation
        document = update_checklist(document, lambda match: "- [x] " + match.group(2) if RUN.match(match.group(2)) else match.group(0))
        if task["id"] in report.review_pending_tasks:
            report.issue("SA-TASK-002", "Verification passed; current review queue items remain unresolved", file=task["path"], task=task)
            all_done = False
        elif problem := call_example_problem(task, document):
            report.issue("SA-TASK-002", f"Checks passed, but {problem}", file=task["path"], task=task)
            all_done = False
        elif manual_checklist(document):
            report.issue("SA-TASK-002", "Verification passed; manual checklist items remain open", file=task["path"], task=task)
            all_done = False
        else:
            document = update_checklist(document, lambda match: "- [x] " + match.group(2) if match.group(2).startswith("Append to `spec/progress.md`") else match.group(0))
            identity = progress_identity(task)
            progress = COMPLETE.sub(lambda match: "" if (Path(match.group(1)).parts[0], match.group(2), match.group(3)) == identity and (identities[identity] == 1 or match.group(1) == task["path"].removeprefix("spec/")) else match.group(0), progress)
            progress = progress.rstrip() + "\n" + task_entry(task) + "\n"
        path.write_text(document, encoding="utf-8")
    confined(project, EVIDENCE).write_text(json.dumps(evidence, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    progress_path.write_text(progress, encoding="utf-8")
    return all_done


def print_report(report: Report, counts: dict, base: str | None, format_name: str, limit: int | None = None, following: dict | None = None):
    diagnostics = sorted(report.diagnostics, key=lambda item: (item.get("file", ""), item.get("line", 0), item["code"], item["message"]))
    errors = sum(item["severity"] == "error" for item in diagnostics)
    result = {"schemaVersion": "1.0", "ruleCatalogVersion": report.catalog["version"], "status": "failed" if errors else "success",
              "base": base, "tasks": counts, "analyzedTasks": report.analyzed_tasks, "rules": report.results(), "diagnostics": diagnostics[:limit],
              "diagnosticCount": len(diagnostics), "diagnosticsTruncated": limit is not None and len(diagnostics) > limit,
              "summary": {"errors": errors, "warnings": sum(item["severity"] == "warning" for item in diagnostics)}}
    if following:
        result["nextTask"] = {key: following[key] for key in ("id", "name", "path")}
    if format_name == "json":
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        for item in diagnostics:
            location = item.get("file", item.get("service", ""))
            if item.get("line"):
                location += f':{item["line"]}'
            task = f' ({item["task"]})' if item.get("task") else ""
            print(f'{item["severity"].upper()} {item["code"]} {location}{task} — {item["message"]}')
        print(f'Architecture check: {errors} errors, {result["summary"]["warnings"]} warnings')
        if counts:
            print(f'Tasks: {counts["closed"]} of {counts["total"]} completed ({counts["complete"]} verified on the current sources), {counts["unfinished"]} unfinished, '
                  f'{counts["existing"]} written before completion was tracked')
        for rule in result["rules"]:
            detail = rule.get("review", {})
            suffix = f' — {detail["total"]} subjects: {detail["counts"]}' if detail else ""
            if detail.get("gate") or detail.get("reason"):
                suffix += f' — {detail.get("gate") or detail.get("reason")}'
            print(f'{rule["code"]} {rule["status"]}: {rule["title"]}{suffix}')
        if following:
            print(f'Next task: {following["path"]} (make next-task)')
    return 1 if errors else 0


def apply_review_results(report, queue, units):
    report.review_results = queue.summaries(units)
    report.review_pending_tasks = {task_id for unit in units if unit["state"] != "ok" for task_id in unit["tasks"]}
    for unit in units:
        if unit["state"] in {"finding", "not_found"}:
            report.issue(unit["rule"], f'Recorded review {unit["state"]}: {unit["subject"]}',
                         file=unit["ledger"], severity="error")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--base", help="Git revision used to identify changed implementation tasks")
    parser.add_argument("--all", action="store_true", help="Analyze all modeled implementations and review all tasks, including unchanged ones")
    parser.add_argument("--changed-only", action="store_true", help="Limit syntax checks to directly changed and selected tasks")
    parser.add_argument("--require-complete", action="store_true", help="Require current evidence for every generated task")
    parser.add_argument("--verify-task", nargs="+", default=[], metavar="TASK", help="Run required checks and record selected tasks; accepts generated task paths or stable IDs")
    parser.add_argument("--format", choices=("human", "json"), default="human")
    parser.add_argument("--diagnostic-limit", type=int, help="Limit returned diagnostic details; full rule status and counts are retained")
    parser.add_argument("--prepare-spec-merge", type=Path, help=argparse.SUPPRESS)
    parser.add_argument("--refresh-task-baseline", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--snapshot-merge-integrity", type=Path, help=argparse.SUPPRESS)
    parser.add_argument("--prepare-merge-integrity", type=Path, nargs=5, help=argparse.SUPPRESS)
    parser.add_argument("--record-merge-integrity", type=Path, help=argparse.SUPPRESS)
    parser.add_argument("--capture-merge-post-inputs", type=Path, help=argparse.SUPPRESS)
    parser.add_argument("--post-hook-ran", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--verification-plan", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--record-verification", help=argparse.SUPPRESS)
    parser.add_argument("--catalog", action="store_true", help="Print the complete versioned rule catalog")
    parser.add_argument("--review-queue", action="store_true", help="Return current review subjects and counts")
    parser.add_argument("--review-answer", help="Record a JSON answer including the issued fingerprints and citations")
    parser.add_argument("--review-summary", action="store_true", help="Return review counts only")
    parser.add_argument("--review-next", action="store_true", help="Return the next actionable review item")
    parser.add_argument("--next-task", action="store_true", help="Show the next task to work on; filter with --owner")
    parser.add_argument("--task-file", metavar="FILE", help="Show the tasks of a file, their review records and open review questions")
    parser.add_argument("--task", help="Filter review subjects by generated task ID or path")
    parser.add_argument("--owner", help="Filter review subjects or the next task by service directory")
    parser.add_argument("--rule", help="Filter review subjects by rule ID")
    parser.add_argument("--subject", help="Select a stable review subject")
    parser.add_argument("--review-filter-stdin", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    if args.snapshot_merge_integrity or args.prepare_merge_integrity or args.capture_merge_post_inputs or args.record_merge_integrity:
        try:
            project = args.project.resolve()
            if args.snapshot_merge_integrity:
                print(json.dumps(snapshot_merge_integrity(project, args.snapshot_merge_integrity.resolve())))
            elif args.prepare_merge_integrity:
                inputs = [p.resolve() for p in args.prepare_merge_integrity]
                print(json.dumps(prepare_merge_integrity(project, *inputs)))
            elif args.capture_merge_post_inputs:
                print(json.dumps(capture_merge_post_inputs(project, read_json(args.capture_merge_post_inputs))))
            else:
                record_merge_integrity(project, read_json(args.record_merge_integrity), args.post_hook_ran)
            return 0
        except (OSError, ValueError, KeyError, TypeError) as error:
            print(f"[SA-GENERATED-001] {error}", file=sys.stderr)
            return 1
    if args.prepare_spec_merge or args.refresh_task_baseline:
        try:
            if args.refresh_task_baseline:
                refresh_task_baseline(args.project.resolve())
            else:
                prepare_spec_merge(args.project.resolve(), args.prepare_spec_merge.resolve())
            return 0
        except (OSError, ValueError, KeyError, TypeError) as error:
            print(f"[SA-TASK-001] {error}", file=sys.stderr)
            return 1
    catalog = read_json(CATALOG)
    if args.catalog:
        print(json.dumps(catalog, indent=2, ensure_ascii=False))
        return 0
    report = Report(catalog)
    report.check("SA-ANALYSIS-001")
    project = args.project.resolve()
    counts, base, following = {}, None, None
    try:
        index = read_json(confined(project, INDEX))
        if index.get("schemaVersion") != "2.0":
            raise ValueError(f"Unsupported architecture task index: {INDEX}")
        from architecture_review import ReviewQueue
        integrity = read_json(confined(project, INTEGRITY))["files"]
        changed, base = changed_files(project, args.base)
        changed = without_checklist_updates(project, index, changed, base)
        queue = ReviewQueue(project, index, catalog, project_files(project), integrity, changed)
        review_tasks = {task["id"] for task in index["tasks"] if args.all or args.require_complete
                        or task["id"] in args.verify_task or task["path"] in args.verify_task}
        if args.next_task:
            result = next_task_view(project, index, queue, args.owner)
            if args.format == "json":
                print(json.dumps(result, ensure_ascii=False))
            else:
                print_next_task(result)
            return 0
        if args.task_file is not None:
            result = tasks_for_file(project, index, queue, args.task_file)
            if args.format == "json":
                print(json.dumps(result, ensure_ascii=False))
            else:
                print_file_tasks(result)
            return 0
        if args.review_answer:
            raw = sys.stdin.read() if args.review_answer == "-" else args.review_answer
            answer = json.loads(raw)
            result = queue.answer_many(answer) if isinstance(answer,list) else queue.answer(answer)
            print(json.dumps(result,ensure_ascii=False))
            return 0
        if args.review_queue or args.review_summary or args.review_next:
            if args.review_filter_stdin:
                filters = json.load(sys.stdin)
                if set(filters) - {"owner", "rule", "task", "subject"}:
                    raise ValueError("Unknown review filter")
                args.owner, args.rule, args.task, args.subject = (filters.get(k) for k in ("owner","rule","task","subject"))
            task_id = args.task
            if task_id:
                task_id = next((t["id"] for t in index["tasks"] if task_id in {t["id"], t["path"]}), None)
                if task_id is None:
                    raise ValueError("Unknown task selection")
            if args.rule and args.rule not in queue.rules:
                raise ValueError("Unknown review rule")
            # Completing a task asks about its description and tests, so list these questions before that,
            # also when Git does not report the function as changed.
            review_tasks |= {identifier for identifier, state in task_states(project, index).items() if state in {"unfinished", "changed"}}
            units = queue.units(rule_id=args.rule,owner=args.owner,task=task_id,subject=args.subject,review_tasks=review_tasks)
            queue.persist_reanchors()
            summaries = queue.summaries(units)
            if args.rule:
                summaries = {args.rule: summaries[args.rule]}
            result = {"rules": summaries}
            if args.review_next:
                result = {"item": queue.item_view(next((u for u in units if args.subject or u["state"] in {"unanswered","stale"}), None))}
            elif not args.review_summary:
                result["items"] = units
            print(json.dumps(result, ensure_ascii=False, indent=2 if args.format == "human" else None))
            return 0
        review_units = queue.units(review_tasks=review_tasks)
        apply_review_results(report, queue, review_units)
        check_integrity(project, report)
        check_tests(project, index, report, changed)
        selected = [task for task in index["tasks"] if task["id"] in args.verify_task or task["path"] in args.verify_task]
        if set(args.verify_task) - {value for task in selected for value in (task["id"], task["path"])}:
            raise ValueError("Unknown task selection")
        verifying = {task["id"] for task in selected}
        if not any(task.get("role") == "query" or task.get("operator") == "statement" for task in index["tasks"]):
            report.not_applicable.update({"SA-QUERY-001", "SA-QUERY-002"})
        if not any(task.get("protocol") == "temporal" for task in index["tasks"]):
            report.not_applicable.add("SA-MODEL-005")
        if not any(task.get("protocol") in {"cron", "temporal"} for task in index["tasks"]):
            report.not_applicable.add("SA-MODEL-006")
        workflow_nodes = check_graph(index, report)
        documents, evidence, counts, _ = check_tasks(project, index, report, changed,
            all_tasks=args.all, require_complete=args.require_complete, verifying=verifying, base=base)
        check_sources(project, index, report, documents, changed, not args.changed_only or args.all or base is None or args.require_complete, verifying, workflow_nodes)
        if args.changed_only and report.analyzed_tasks < sum(bool(task.get("implementation")) for task in index["tasks"]):
            report.unverified.update({"SA-MAKER-001", "SA-MAKER-002", "SA-MAKER-004", "SA-MAKER-007", "SA-CONTEXT-001", "SA-TRANSPORT-001", "SA-CONFIG-001", "SA-TASK-005"})
        if selected:
            integration = any(queue.needs_integration_test(task) for task in selected)
            blocking = [item for item in report.diagnostics if item["severity"] == "error" and item["code"] not in {"SA-TASK-002", "SA-TASK-003"}]
            if not blocking and args.verification_plan:
                commands = verification_commands(selected, documents, integration)
                print(f"fingerprint:{fingerprint(project)}")
                for command in commands:
                    print(f"target:{command[-1]}")
                return 0
            if not blocking and args.record_verification:
                if record_verification(project, report, selected, documents, evidence, args.record_verification, integration):
                    following = next_task(index, task_states(project, index))
                final_task_report = Report(catalog)
                final_task_report.review_pending_tasks = report.review_pending_tasks
                _, _, counts, _ = check_tasks(project, index, final_task_report, changed,
                    all_tasks=args.all, require_complete=args.require_complete, verifying=set(), base=base)
                report.diagnostics = [diagnostic for diagnostic in report.diagnostics if diagnostic["code"] != "SA-TASK-004"]
                report.diagnostics.extend(diagnostic for diagnostic in final_task_report.diagnostics if diagnostic["code"] == "SA-TASK-004")
            elif not args.verification_plan and not args.record_verification:
                raise ValueError("Run --verify-task through the generated architecture-check launcher")
    except (OSError, ValueError, KeyError, TypeError) as error:
        if args.review_queue or args.review_answer or args.review_summary or args.review_next:
            print(json.dumps({"status":"failed","error":str(error)},ensure_ascii=False))
            return 1
        if args.task_file is not None or args.next_task:
            print(str(error), file=sys.stderr)
            return 1
        report.issue("SA-ANALYSIS-001", str(error))
        report.unverified.update(rule["id"] for rule in catalog["rules"] if rule["severity"] != "review" and rule["id"] not in report.applied)
    return print_report(report, counts, base, args.format, args.diagnostic_limit, following)


if __name__ == "__main__":
    raise SystemExit(main())
