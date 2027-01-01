"""Dynamic review subjects, auditable verdicts and the shared CLI write path."""
from __future__ import annotations

import fcntl
import fnmatch
import hashlib
import json
import os
import re
import tempfile
import unicodedata
from collections import Counter, defaultdict
from functools import cached_property
from pathlib import Path

import yaml

from architecture_syntax_generated import Syntax, parser_for, walk


REVIEW_LINE = re.compile(
    r"^- \[x\] (?P<rule>SA-[A-Z]+-\d+) — (?:(?P<subject>`[^`\n]+`) — )?"
    r"(?P<verdict>ok|finding|not_found|blocked) — (?P<evidence>.*) — "
    r"`subject:(?P<subject_hash>[0-9a-f]{12}) rule:(?P<rule_hash>[0-9a-f]{12})`$"
)
CITATION = re.compile(r'`([^\x60\n]+):(\d+)` ("(?:[^"\\]|\\.)*")')
VERDICTS = {"ok", "finding", "not_found", "blocked"}
DURABLE_CONNECTORS = {"Temporal","Kafka","JetStream","RabbitMQ","RedisStreams","Pulsar"}
IGNORED_MODEL_KEYS = {"appearance", "xPos", "yPos", "id", "idService", "idSource", "idSources", "idEndpoint"}
SCALAR_TYPE = {
    "golang": r"(?:(?:time\.)?Duration|string|bool|u?int(?:8|16|32|64)?|float(?:32|64)|byte|rune)",
    "python": r"(?:str|int|float|bool|(?:datetime\.)?timedelta)",
    "typescript": r"(?:string|number|boolean|bigint)",
    "rust": r"(?:(?:std::time::)?Duration|String|bool|[iu](?:8|16|32|64|128|size)|f(?:32|64))",
    "cppCoro": r"(?:bool|int|double|float|long|unsigned|std::string|std::chrono::\w+|(?:std::)?u?int(?:8|16|32|64)_t)",
    "cppUserver": r"(?:bool|int|double|float|long|unsigned|std::string|std::chrono::\w+|(?:std::)?u?int(?:8|16|32|64)_t)",
}
TARGET_SUFFIXES = {"golang": {".go"}, "python": {".py"}, "typescript": {".ts", ".tsx"},
                   "rust": {".rs"}, "cppCoro": {".cpp", ".cc", ".cxx", ".hpp", ".h"},
                   "cppUserver": {".cpp", ".cc", ".cxx", ".hpp", ".h"}}


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()[:12]


def normalize(value):
    if isinstance(value, dict):
        return {key: normalize(item) for key, item in value.items() if key not in IGNORED_MODEL_KEYS}
    if isinstance(value, list):
        return [normalize(item) for item in value]
    return value


def location_tree(node, prefix=()):
    if isinstance(node, yaml.MappingNode):
        for key, child in node.value:
            path = (*prefix, key.value)
            yield path, (key.start_mark.line + 1, child.end_mark.line + 1)
            yield from location_tree(child, path)


def compact(name):
    return re.sub(r"[^a-z0-9]", "", name.lower())


def test_file(relative):
    path = Path(relative)
    return any(part in {"test", "tests", "__tests__", "generated"} for part in path.parts) or bool(
        re.search(r"(?:^test_|_test\.|\.test\.|\.spec\.|test\.cpp$)", path.name))


MANUAL_TESTS = "spec/manual-tests.md"
MANUAL_TEST = re.compile(r"^- `([^`]+)`[ \t]+[-–—][ \t]+\S.*?[ \t]+[-–—][ \t]+`make [^`]+`[ \t]*$", re.M)
TEST_NAME = re.compile(r"^test_.*\.py$|_test\.(?:py|go|cpp|cc|cxx)$|\.(?:test|spec)\.(?:tsx?|[cm]?js)$")
# How a test declares that it needs a real database, broker or service, and what
# a script contains when it runs such tests.
INTEGRATION_TEST = {
    ".go": (re.compile(r"^//go:build\b.*\bintegration\b", re.M), re.compile(r"-tags[= ]['\"]?\S*\bintegration\b")),
    ".py": (re.compile(r"\bmark\.integration\b"), re.compile(r"-m[= ]?['\"]?integration\b")),
    ".rs": (re.compile(r"#\[ignore\b[^\]]*\bintegration\b"), re.compile(r"--(?:include-)?ignored\b")),
}
INTEGRATION_NAME = re.compile(r"(?:\.integration\.(?:test|spec)\.(?:tsx?|[cm]?js)|_integration_test\.(?:cpp|cc|cxx))$")
CONDITIONAL_SKIP = {
    ".go": r"\b(?:Getenv|LookupEnv)\([\s\S]{0,300}?\.Skip(?:f|Now)?\(",
    ".py": r"\b(?:environ|getenv)\b[\s\S]{0,300}?\b(?:SkipTest|skipTest|pytest\.skip)\(|\b(?:skipif|skipIf|skipUnless)\([^\n]{0,200}\b(?:environ|getenv)\b",
    ".ts": r"\bprocess\.env\b[^\n]{0,200}\bskip\b|\bskip(?:If)?\b[^\n]{0,200}\bprocess\.env\b",
    ".cpp": r"\bgetenv\([\s\S]{0,300}?\bGTEST_SKIP\(",
}
CONDITIONAL_SKIP = {suffix: re.compile(pattern) for suffix, pattern in CONDITIONAL_SKIP.items()}


def is_test(relative):
    return bool(TEST_NAME.search(Path(relative).name)) and "generated" not in relative


def language_suffix(relative):
    return {".tsx": ".ts", ".js": ".ts", ".cjs": ".ts", ".mjs": ".ts", ".cc": ".cpp", ".cxx": ".cpp"}.get(Path(relative).suffix, Path(relative).suffix)


def is_integration_test(relative, source):
    marker = INTEGRATION_TEST.get(Path(relative).suffix)
    return bool(INTEGRATION_NAME.search(relative) or marker and marker[0].search(source))


SCRIPT_SUFFIXES = {".sh", ".py", ".js", ".cjs", ".mjs"}
CHECK_SCRIPT = re.compile(r"^(?:check|test|verify)[-_].*\.(?:sh|py|[cm]?js)$")


def is_command(relative):
    path = Path(relative)
    return path.suffix in {".mk", ".yml", ".yaml", ".cmake"} or path.name == "CMakeLists.txt" or path.name.startswith(("Makefile", "Dockerfile"))


def is_runner(relative):
    return is_command(relative) or Path(relative).suffix in SCRIPT_SUFFIXES


class TestInventory:
    """Finds tests that no command runs. Reads files only, starts nothing."""

    def __init__(self, project, services, files):
        self.services = {item["directory"]: item["target"] for item in services}
        self.tests = {}
        self.packages = set()
        commands, scripts = [], {}
        for relative, path in files:
            name = Path(relative).name
            text = path.read_text(encoding="utf-8", errors="replace")
            if is_test(relative):
                self.tests[relative] = text
            elif is_command(relative) or name == "package.json":
                commands.append(text)
                if name == "package.json" and '"test' in text:
                    self.packages.add(Path(relative).parent)
            elif Path(relative).suffix in SCRIPT_SUFFIXES:
                scripts[relative] = text
        # A script counts only when a make target, CI, an image or another
        # counted script calls it: tests of a forgotten script are not run.
        self.runners = ""
        self.names, self.words = set(), set()
        reached = commands
        while reached:
            text = "\n".join(reached).replace("\\\n", " ")
            self.runners += "\n" + text
            self.names.update(re.findall(r"[\w.-]+", text))
            self.words.update(re.findall(r"\w+", text))
            # Explicit module names may contain hyphens when loaded with
            # importlib (e.g. module('check-owned-candidate')). The word
            # tokenizer separates hyphens, so retain the exact name too.
            called = [relative for relative in scripts if Path(relative).name in self.names
                      or relative.endswith(".py") and (Path(relative).stem in self.words
                                                      or Path(relative).stem in self.names)]
            reached = [scripts.pop(relative) for relative in called]
        self.forgotten = sorted(relative for relative in scripts if CHECK_SCRIPT.match(Path(relative).name) and "generated" not in relative)
        # "discover -s dir -p pattern", "pytest dir" and "node --test dir/*.test.js"
        # run files that are not named one by one.
        self.python_runs, self.go_words, self.patterns = [], set(), set()
        for line in self.runners.splitlines():
            if re.search(r"\bgo\b.{0,20}\btest\b|\bGO\b.{0,5}\btest\b", line):
                self.go_words.update(re.findall(r"[\w.-]+", line))
            if re.search(r"\bpytest\b|\bdiscover\b", line):
                pattern = re.search(r"-p[= ]\s*['\"]?([\w*?.\[\]-]+)", line)
                self.python_runs.append((set(re.findall(r"[\w.-]+", line)), pattern.group(1) if pattern else "*"))
            if "*" in line and "--test" in line:
                self.patterns.update(re.findall(r"[\w.-]*\*[\w.*-]*", line))
        document = project / MANUAL_TESTS
        self.manual = set(MANUAL_TEST.findall(document.read_text(encoding="utf-8"))) if document.is_file() else set()
        self.known = {relative for relative in self.manual if (project / relative).is_file()}

    def runs(self, relative):
        path = Path(relative)
        suffix = language_suffix(relative)
        if is_integration_test(relative, self.tests[relative]) and suffix in INTEGRATION_TEST:
            return bool(INTEGRATION_TEST[suffix][1].search(self.runners))
        if path.name in self.names or path.stem in self.words:
            return True
        parents = path.parts[:-1]
        target = self.services.get(path.parts[0])
        if suffix == ".go":
            return target == "golang" or any(part in self.go_words for part in parents)
        if suffix == ".py":
            if target == "python" and len(parents) > 1 and parents[1] == "tests":
                return True
            return any((not parents or set(parents) & words) and fnmatch.fnmatchcase(path.name, pattern)
                       for words, pattern in self.python_runs)
        if suffix == ".ts":
            if INTEGRATION_NAME.search(relative):
                return bool(re.search(r"\.integration\.|\btest:integration\b", re.sub(r"!\([^)]*\)", "", self.runners)))
            return any(parent in self.packages for parent in path.parents) or any(
                pattern.strip("*.") and fnmatch.fnmatchcase(path.name, pattern) for pattern in self.patterns)
        return False

    @staticmethod
    def skips_itself(relative, source):
        """A skip without the variable is normal for a helper that the same file
        starts as a child process with that variable."""
        pattern = CONDITIONAL_SKIP.get(language_suffix(relative))
        for match in pattern.finditer(source) if pattern else ():
            variable = re.search(r"(?:getenv|Getenv|LookupEnv)\(\s*['\"]?(\w+)", match.group())
            if not variable or not re.search(rf"\b{variable.group(1)}\b['\"]?\s*\+?\s*['\"]?=(?!=)", source):
                return True
        return False

    def problems(self):
        """Yield rule, file and explanation of every test that is silently not run."""
        for relative in sorted(self.manual - self.known):
            yield "SA-TEST-002", MANUAL_TESTS, f"Listed manual test does not exist: {relative}"
        for relative, source in sorted(self.tests.items()):
            if relative in self.manual:
                continue
            if not self.runs(relative):
                yield "SA-TEST-002", relative, "No command of the project runs this test"
            if self.skips_itself(relative, source):
                yield "SA-TEST-003", relative, "The test is skipped when an environment variable is missing, and the run still succeeds"
        for relative in self.forgotten:
            if relative not in self.manual:
                yield "SA-TEST-002", relative, "No make target, CI job or used script calls this check"


def matches_code(form, relative, source):
    if any(fnmatch.fnmatchcase(relative, pattern) or fnmatch.fnmatchcase(Path(relative).name, pattern)
           for pattern in form.get("exclude",[])):
        return False
    return (not form.get("declares") or re.search(form["declares"],source,flags=re.M)) and (
        not form.get("contains") or any(symbol in source for symbol in form["contains"]))


def has_unreturned_cpp_async(syntax, pattern):
    for node in syntax.nodes:
        if node.type != "call_expression":
            continue
        function = syntax.source(node.child_by_field_name("function"))
        if not re.search(pattern, function + "("):
            continue
        # A directly returned userver task transfers lifetime ownership to its
        # caller. The generated maker wrapper is not detached child work.
        if function in {"userver::utils::Async", "userver::utils::AsyncNoSpan"} and node.parent and node.parent.type == "return_statement":
            continue
        return True
    return False


def in_sources(citation, sources):
    return any(s["file"] == citation["file"] and s["first"] <= citation["line"] <= s["last"] for s in sources)


def code_evidence(citations, sources):
    suffixes = set().union(*TARGET_SUFFIXES.values())
    return sum(Path(c["file"]).suffix in suffixes and in_sources(c, sources) for c in citations)


def write_ledger(path, text):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as handle:
        handle.write(text)
        temporary = Path(handle.name)
    try:
        temporary.chmod(0o644)
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def contains_scalar_dependency(syntax):
    # Inspect the declared type, never generic type arguments such as map[string]Capability.
    declarations = syntax.declared_types()
    if syntax.target == "typescript":
        declarations.update({syntax.name(node): node for node in syntax.nodes if node.type == "interface_declaration"})
    for name,declaration in declarations.items():
        if not name.endswith("Dependencies") or name.lower() == "servicedependencies":
            continue
        for node in walk(declaration):
            if node.type not in {"field_declaration","assignment","typed_parameter","typed_default_parameter",
                                 "public_field_definition","property_signature","required_parameter","optional_parameter"}:
                continue
            type_name = syntax.source(node.child_by_field_name("type")).strip().lstrip(":").strip()
            type_name = re.sub(r"^(?:Optional\[|Option<|std::optional<)(.*)[>\]]$",r"\1",type_name)
            type_name = re.sub(r"\s*\|\s*(?:None|null|undefined)$","",type_name).strip().lstrip("*").strip()
            if re.fullmatch(SCALAR_TYPE[syntax.target], type_name):
                return True
    return False


def mask_non_code(syntax):
    text = bytearray(syntax.text)
    for node in syntax.nodes:
        if node.type in {"comment","line_comment","block_comment","string_literal","string","raw_string_literal",
                         "interpreted_string_literal","template_string","doc_comment","raw_string"}:
            start,end = node.start_byte,node.end_byte
            text[start:end] = bytes(10 if byte==10 else 32 for byte in text[start:end])
    return text.decode("utf-8",errors="replace")


def maker_customizations(syntax, maker, aliases=()):
    """Select the actual assignment syntax, including its captured local factory."""
    if not maker:
        return []
    stems = {compact(maker).removeprefix("make"), *(compact(alias) for alias in aliases)}
    assignments = []
    for node in syntax.nodes:
        if node.type not in {"assignment_statement","assignment_expression","assignment"}:
            continue
        left = node.child_by_field_name("left")
        right = node.child_by_field_name("right")
        if not left or not right:
            continue
        match = re.search(r"\bmakers_?\.([A-Za-z_]\w*)\s*$",syntax.source(left))
        if not match or compact(match.group(1)).removesuffix("maker") not in stems:
            continue
        # The assignment node covers multiline signatures and the whole closure.
        # Python registers a local factory by name after its definition.
        value = syntax.source(right).strip()
        if syntax.target == "python" and re.fullmatch(r"\w+",value):
            local = next((candidate for candidate in reversed(syntax.nodes)
                          if candidate.type == "function_definition" and syntax.name(candidate)==value
                          and candidate.start_byte < node.start_byte),None)
            if local:
                assignments.append((local.start_point.row+1,local.end_point.row+1,syntax.source(local)))
        # Rust closures can move a local binding into the actual maker.
        # Include only preceding bindings referenced by this assignment.
        if syntax.target == "rust":
            identifiers = {syntax.source(child) for child in walk(right) if child.type=="identifier"}
            for sibling in node.parent.parent.named_children if node.parent and node.parent.parent else ():
                if sibling.type != "let_declaration" or sibling.start_byte >= node.start_byte:
                    continue
                variable = syntax.source(sibling.child_by_field_name("pattern"))
                if variable in identifiers:
                    assignments.append((sibling.start_point.row+1,sibling.end_point.row+1,syntax.source(sibling)))
        assignments.append((node.start_point.row+1,node.end_point.row+1,syntax.source(node)))
    return assignments


class ReviewQueue:
    def __init__(self, project, index, catalog, files, integrity, changed=()):
        self.changed = set(changed)
        self.project = project
        self.index = index
        self.rules = {r["id"]: r for r in catalog["rules"] if r["verificationMode"] == "review"}
        self.tasks = index["tasks"]
        self.tasks_by_file = defaultdict(list)
        self.tasks_by_node = defaultdict(list)
        self.pipeline_dirs = {}
        for task in self.tasks:
            self.pipeline_dirs[(task["owner"],task.get("pipeline",""))] = Path(task["path"]).parent.as_posix()
            if task.get("implementation"):
                self.tasks_by_file[task["implementation"]].append(task)
            for use in task.get("uses", []):
                self.tasks_by_node[(use["service"], use["stream"])].append(task)
        self.services = {item["directory"]: item for item in index["services"]}
        self.services_by_key = {item["key"]: item for item in index["services"]}
        self.streams_by_use = {(item["key"],stream["key"]):stream for item in index["services"] for stream in item["streams"]}
        self.source = {}
        self.parsers = {}
        self.syntax_cache = {}
        self.test_words = {}
        self.files = dict(files)
        for relative, path in self.files.items():
            service = next((s for s in self.services if relative.startswith(s + "/")), None)
            if not service and relative in self.tasks_by_file:
                task = self.tasks_by_file[relative][0]
                service = task["owner"]
                if service not in self.services:
                    service = next((self.services_by_key[use["service"]]["directory"] for use in task.get("uses",[]) if use["service"] in self.services_by_key),None)
            if not service or relative in integrity or test_file(relative):
                continue
            if path.suffix not in TARGET_SUFFIXES.get(self.services[service]["target"], set()):
                continue
            if ".generated." in relative or "_generated." in relative:
                continue
            self.source[relative] = (service, path.read_text(encoding="utf-8"))
        self.graph_path = next(iter(sorted((project / "graph").glob("*.generated.yaml"))), None)
        self.graph = {}
        self.locations = {}
        if self.graph_path:
            document = self.graph_path.read_text(encoding="utf-8")
            try:
                self.graph = yaml.safe_load(document) or {}
                self.locations = dict(location_tree(yaml.compose(document)))
            except yaml.YAMLError as error:
                raise ValueError(f"Cannot read review graph: {error}") from error
            self.graph_path = self.graph_path.relative_to(project).as_posix()
        self.graph_services = self.graph.get("services", {})
        self.endpoints = defaultdict(list)
        for key, connector in self.graph.get("dataConnectors", {}).items():
            for endpoint, definition in connector.get("endpoints", {}).items():
                self.endpoints[endpoint].append((key, connector, definition))
        self.ledger = self.read_ledger()
        self.reanchors = defaultdict(dict)
        self.source_lines = {}
        self.generated_makers = defaultdict(list)
        for relative in integrity:
            if "maker" not in Path(relative).name.lower() or "generated" not in Path(relative).name:
                continue
            owner = relative.split("/",1)[0]
            if owner in self.services and Path(relative).suffix in TARGET_SUFFIXES.get(self.services[owner]["target"],set()):
                path = self.safe_file(relative)
                if path.is_file():
                    self.generated_makers[owner].append((relative,path.read_text(encoding="utf-8").splitlines()))

    def safe_file(self, relative):
        if Path(relative).is_absolute() or ".." in Path(relative).parts:
            raise ValueError(f"Expected a project-relative path: {relative}")
        path = (self.project / relative).resolve()
        if not path.is_relative_to(self.project) or path == self.project:
            raise ValueError(f"Path outside project: {relative}")
        return path

    def excerpt(self, relative, first=1, last=None):
        path = self.safe_file(relative)
        if not path.is_file():
            raise ValueError(f"Missing review source: {relative}")
        if relative not in self.source_lines:
            self.source_lines[relative] = path.read_text(encoding="utf-8").splitlines()
        return dict(file=relative, first=first, last=last or len(self.source_lines[relative]))

    def graph_excerpt(self, path):
        first, last = self.locations[path]
        return self.excerpt(self.graph_path, first, last)

    def read_ledger(self):
        ledger = {}
        for path in sorted((self.project / "spec").rglob("review*.md")):
            if path.name != "review.md" and not path.name.startswith("review-"):
                continue
            document = path.read_text(encoding="utf-8")
            identity = re.search(r"^\| Identity \| `([^`]+)` \|$",document,re.M)
            for line in document.splitlines():
                match = REVIEW_LINE.fullmatch(line)
                if not match:
                    continue
                row = match.groupdict()
                row["subject"] = row["subject"].strip("`") if row["subject"] else identity.group(1) if identity else ""
                if not row["subject"]:
                    continue
                row["file"] = path.relative_to(self.project).as_posix()
                row["line"] = line
                row["cite"] = [{"file": item.group(1), "line": int(item.group(2)), "fragment": json.loads(item.group(3))}
                               for item in CITATION.finditer(row["evidence"])]
                key = (row["rule"], row["subject"])
                if key in ledger:
                    raise ValueError(f"Duplicate review entry: {key}")
                ledger[key] = row
        return ledger

    def audit(self, citations, *, reanchor=False, sources=()):
        for citation in citations:
            relative = citation["file"]
            if relative not in self.source_lines:
                self.source_lines[relative] = self.safe_file(relative).read_text(encoding="utf-8").splitlines()
            lines = self.source_lines[relative]
            line, fragment = citation["line"], citation["fragment"]
            if not isinstance(line, int) or not isinstance(fragment, str) or not fragment.strip() or line < 1:
                return False
            # An exact supplemental citation can be outside an issued excerpt,
            # including in the same file. Answer validation permits this and
            # make_unit separately requires evidence in the issued sources.
            # Only relocation must stay within the issued ranges: never guess
            # where a changed supplemental line moved.
            if line <= len(lines) and fragment in lines[line - 1]:
                continue
            matches = [number for number, content in enumerate(lines, 1)
                       if fragment in content and in_sources({**citation,"line":number},sources)] if reanchor else []
            if len(matches) != 1:
                return False
            citation["line"] = matches[0]
        return True

    def persist_reanchors(self):
        # Only rewrite an unchanged ledger row with the same verdict and both
        # fingerprints; concurrent new answers always win.
        for relative, replacements in sorted(self.reanchors.items()):
            path = self.safe_file(relative)
            fd = os.open(path.parent, os.O_RDONLY)
            try:
                fcntl.flock(fd, fcntl.LOCK_EX)
                original = path.read_text(encoding="utf-8")
                rows = []
                for line in original.splitlines(keepends=True):
                    content = line.rstrip("\r\n")
                    rows.append(replacements.get(content, content) + line[len(content):])
                updated = "".join(rows)
                if updated != original:
                    write_ledger(path, updated)
            finally:
                os.close(fd)
        self.reanchors.clear()

    def make_unit(self, rule, subject, owner, pipeline, ledger, content, excerpts, tasks=()):
        key = (rule["id"], subject)
        unit = dict(rule=rule["id"], subject=subject, owner=owner, pipeline=pipeline, ledger=ledger,
                    tasks=sorted(set(tasks)), requirement=rule["requirement"], remediation=rule["remediation"],
                    evidence=rule["evidence"], subject_fingerprint=fingerprint(content),
                    rule_fingerprint=fingerprint([rule["requirement"], rule["evidence"]]), sources=excerpts)
        old = self.ledger.get(key)
        if old:
            # Keep a matching record addressable when its task is moved.
            unit["ledger"] = old["file"]
        unit["state"] = "unanswered"
        if old:
            if old["subject_hash"] != unit["subject_fingerprint"] or old["rule_hash"] != unit["rule_fingerprint"]:
                unit["state"] = "stale"
            else:
                try:
                    citations = [dict(c) for c in old["cite"]]
                    valid = self.audit(citations,reanchor=True,sources=excerpts)
                    if old["verdict"]=="ok":
                        valid = valid and len({(c["file"],c["line"],c["fragment"]) for c in citations}) >= rule["evidence"]["cite"]
                    if old["verdict"]=="finding":
                        valid = valid and bool(citations)
                    if old["verdict"]=="not_found":
                        valid = valid and not citations
                    if citations:
                        valid = valid and any(in_sources(c, excerpts) for c in citations)
                    if old["verdict"] in {"ok", "finding"}:
                        valid = valid and code_evidence(citations, excerpts) >= rule["evidence"].get("codeCite", 0)
                except (OSError, ValueError):
                    valid = False
                unit["state"] = old["verdict"] if valid else "stale"
                if valid:
                    unit["citations"] = citations
                    if citations != old["cite"]:
                        new_lines = iter(c["line"] for c in citations)
                        replacement = CITATION.sub(lambda m: f'`{m.group(1)}:{next(new_lines)}` {m.group(3)}', old["line"])
                        self.reanchors[old["file"]][old["line"]] = replacement
            if unit["state"] in {"finding", "not_found"}:
                unit["guidance"] = rule["guidance"]
        return unit

    def syntax(self, relative, owner, source):
        if relative not in self.syntax_cache:
            target = self.services[owner]["target"]
            syntax = Syntax(target,source.encode("utf-8"),parser_for(target,self.parsers))
            self.syntax_cache[relative] = (syntax,mask_non_code(syntax))
        return self.syntax_cache[relative]

    def related_tests(self, task):
        """Tests of the task, tests beside its implementation that call it, and
        tests of the same service or of shared code that use its types."""
        relative = task.get("implementation")
        if relative not in self.source:
            return []
        owner, source = self.source[relative]
        syntax, _ = self.syntax(relative, owner, source)
        types = {name for name in syntax.declared_types() if len(name) > 7} | {task.get("maker")} - {None, ""}
        # Methods such as Process have the same name in every function object.
        functions = {syntax.name(node) for node in syntax.nodes
                     if node.type in {"function_declaration", "function_definition", "function_item"}
                     and node.parent.type not in {"block", "declaration_list", "field_declaration_list"}} - {None, ""}
        target = self.services[owner]["target"]
        suffixes = TARGET_SUFFIXES[target]
        # A Go package-private declaration cannot be referenced by a different
        # package, even when an unrelated local variable has the same spelling.
        # Keep same-package tests (including private helpers) and exported
        # declaration matches; other runtimes have different visibility rules.
        def exported_go_name(name):
            return bool(name) and unicodedata.category(name[0]) == "Lu"

        def go_package(parsed):
            clause = next((node for node in parsed.root.named_children if node.type == "package_clause"), None)
            if clause is None:
                return ""
            identifier = next((node for node in clause.named_children if node.type == "package_identifier"), None)
            return parsed.source(identifier)

        exported_types = {name for name in types if exported_go_name(name)} if target == "golang" else types
        exported_functions = {name for name in functions if exported_go_name(name)} if target == "golang" else functions
        implementation_package = go_package(syntax) if target == "golang" else ""
        result = []
        for candidate, path in sorted(self.files.items()):
            if not is_test(candidate) or path.suffix not in suffixes:
                continue
            service = candidate.split("/", 1)[0]
            if candidate != task.get("test") and service in self.services and service != owner:
                continue
            if candidate not in self.test_words:
                text = path.read_text(encoding="utf-8", errors="replace")
                self.test_words[candidate] = text, set(re.findall(r"\w+", text))
            text, words = self.test_words[candidate]
            beside = Path(candidate).parent == Path(relative).parent
            if target == "golang":
                same_package = beside
                if beside and implementation_package and words & ((types - exported_types) | (functions - exported_functions)):
                    test_syntax, _ = self.syntax(candidate, owner, text)
                    test_package = go_package(test_syntax)
                    same_package = not test_package or test_package == implementation_package
                visible_types = types if same_package else exported_types
                visible_functions = functions if same_package else exported_functions
            else:
                visible_types, visible_functions = types, functions
            if candidate == task.get("test") or words & visible_types or beside and words & visible_functions:
                result.append((candidate, text))
        return result

    def related_test_units(self, rule, review_tasks=()):
        # Incremental checks ask about changed functions. An explicit task
        # review, full audit or existing ledger also requires current evidence.
        for task in sorted(self.tasks, key=lambda item: item["id"]):
            relative = task.get("implementation")
            if relative not in self.source or not (self.changed & {relative, task.get("test")}
                    or task["id"] in review_tasks or (rule["id"], task["id"]) in self.ledger):
                continue
            tests = self.related_tests(task)
            if not tests:
                continue
            content = [self.source[relative][1], *([name, text] for name, text in tests)]
            excerpts = [self.excerpt(relative), *(self.excerpt(name) for name, _ in tests)]
            ledger = str(Path(task["path"]).with_name(Path(task["path"]).name.replace("task-", "review-", 1)))
            yield self.make_unit(rule, task["id"], self.source[relative][0], task.get("pipeline", ""), ledger,
                                 content, excerpts, [task["id"]])

    def described_behaviour_units(self, rule, review_tasks=()):
        for task in sorted(self.tasks, key=lambda item: item["id"]):
            relative = task.get("implementation")
            if relative not in self.source or not (self.changed & {relative, task["path"]}
                    or task["id"] in review_tasks or (rule["id"], task["id"]) in self.ledger):
                continue
            lines = self.safe_file(task["path"]).read_text(encoding="utf-8").splitlines()
            first = next((n for n, line in enumerate(lines, 1) if line.strip() == "## Behaviour"), None)
            if first is None:
                continue
            last = next((n - 1 for n, line in enumerate(lines[first:], first + 1) if line.startswith("## ")), len(lines))
            behaviour = "\n".join(lines[first:last]).strip()
            if not behaviour:
                continue
            ledger = str(Path(task["path"]).with_name(Path(task["path"]).name.replace("task-", "review-", 1)))
            yield self.make_unit(rule, task["id"], self.source[relative][0], task.get("pipeline", ""), ledger,
                                 [behaviour, self.source[relative][1]],
                                 [self.excerpt(relative), self.excerpt(task["path"], first, last)], [task["id"]])

    def needs_integration_test(self, task):
        relative = task.get("implementation")
        return any(is_integration_test(name, text) for name, text in self.related_tests(task)) or (
            relative in self.source and is_integration_test(relative, self.source[relative][1]))

    def code_units(self, rule, forms):
        for relative, (owner, source) in sorted(self.source.items()):
            form = forms.get(self.services[owner]["target"])
            tasks = sorted(self.tasks_by_file.get(relative, []),key=lambda t:t["id"])
            if not form or not matches_code(form,relative,source):
                continue
            syntax, code = self.syntax(relative,owner,source)
            if not matches_code(form,relative,code):
                continue
            if form.get("excludeReturnedTasks") and not has_unreturned_cpp_async(syntax, form["declares"]):
                continue
            if form.get("scalarDependency") and not contains_scalar_dependency(syntax):
                continue
            if rule["id"] in {"SA-MAKER-003","SA-MAKER-005"} and not tasks:
                # A call to an existing C++ maker in the customization hook is not a maker declaration.
                if "/app/" in relative:
                    continue
            task = tasks[0] if tasks else None
            if task:
                ledger = str(Path(task["path"]).with_name(Path(task["path"]).name.replace("task-", "review-", 1)))
                subject = task["id"]
                pipeline = task.get("pipeline", "")
            else:
                ledger = f"spec/{owner}/review.md"
                subject = f"{owner}/code/{relative.removeprefix(owner + '/')}"
                pipeline = ""
            content = [source]
            excerpts = [self.excerpt(relative)]
            if "constructor-references" in rule.get("fingerprint",[]):
                names = {name for name in syntax.functions() if re.match(r"(?:New[A-Z]|new_|new[A-Z]|new$)",name)}
                if not names:
                    continue
                patterns = [re.escape(name) for name in sorted(names-{"new"})]
                if "new" in names and syntax.target=="rust":
                    for node in syntax.nodes:
                        if node.type=="impl_item" and any(child.type=="function_item" and syntax.name(child)=="new" for child in walk(node.child_by_field_name("body"))):
                            owner_type=syntax.source(node.child_by_field_name("type"))
                            patterns.append(re.escape(owner_type)+r"::new")
                if not patterns:
                    continue
                pattern = re.compile(r"\b(?:"+"|".join(patterns)+r")\b")
                for candidate,path in self.files.items():
                    if candidate == relative or not candidate.startswith(owner+"/") or path.suffix not in TARGET_SUFFIXES[self.services[owner]["target"]]:
                        continue
                    for number,line in enumerate(path.read_text(encoding="utf-8").splitlines(),1):
                        if pattern.search(line):
                            content.append([candidate,line.strip()])
                            excerpts.append(self.excerpt(candidate,number,number))
            if "maker-customization" in rule.get("fingerprint", []):
                maker_uses = defaultdict(set)
                for task_item in tasks:
                    maker = task_item.get("maker")
                    if not maker:
                        continue
                    maker_uses[(owner,maker)]
                    for use in task_item.get("uses",[]):
                        service = self.services_by_key.get(use["service"])
                        stream = self.streams_by_use.get((use["service"],use["stream"]))
                        if service and stream:
                            maker_uses[(service["directory"],maker)].add(stream["name"])
                for (used_owner,maker),aliases in sorted(maker_uses.items()):
                    for candidate, (candidate_owner,candidate_source) in self.source.items():
                        if candidate_owner != used_owner or candidate == relative or "/app/" not in candidate:
                            continue
                        candidate_syntax,_ = self.syntax(candidate,candidate_owner,candidate_source)
                        for first,last,block in maker_customizations(candidate_syntax,maker,aliases):
                            content.append([candidate,block])
                            excerpts.append(self.excerpt(candidate,first,last))
                    # Generated defaults are evidence, not editable customization.
                    for candidate,lines in self.generated_makers[used_owner]:
                        for number,line in enumerate(lines,1):
                            if re.search(r"\b"+re.escape(maker)+r"\b",line):
                                excerpts.append(self.excerpt(candidate,max(1,number-2),min(len(lines),number+3)))
                                content.append([candidate,line.strip()])
            yield self.make_unit(rule, subject, owner, pipeline, ledger, content, excerpts, [t["id"] for t in tasks])

    def pipeline_ledger(self, owner, pipeline):
        directory = self.pipeline_dirs.get((owner,pipeline))
        if directory is None:
            segment = re.sub(r"([a-z0-9])([A-Z])",r"\1_\2",pipeline)
            segment = re.sub(r"[^a-zA-Z0-9]+","_",segment).strip("_").lower() or "default"
            directory = f"spec/{owner}/{segment}"
        return directory + "/review.md"

    def service_index(self, definition):
        return next((value for value in self.services.values() if value["name"] == definition.get("name")), None)

    @cached_property
    def nodes(self):
        entries = []
        for service_key, service in self.graph_services.items():
            indexed = self.service_index(service)
            if not indexed:
                continue
            owner = indexed["directory"]
            names = {stream["key"]: f'{stream["pipeline"]}/{stream["key"]}' for stream in indexed["streams"]}
            edges = defaultdict(list)
            for edge in indexed.get("links",[]):
                normalized = {**edge,"from":names.get(edge["from"]),"to":names.get(edge["to"])}
                edges[edge["from"]].append(normalized)
                if edge["to"] != edge["from"]:
                    edges[edge["to"]].append(normalized)
            for pipeline,nodes in service.get("pipelines",{}).items():
                for key,node in nodes.items():
                    if not isinstance(node, dict) or "type" not in node:
                        continue
                    tasks = self.tasks_by_node.get((indexed["key"],key),[])
                    connections = edges[key]
                    endpoints = self.endpoints.get(node.get("endpoint"),[])
                    entries.append((service_key,owner,pipeline,key,node,endpoints,connections,tasks))
        return entries

    @cached_property
    def durable_paths(self):
        downstream=defaultdict(set)
        pending=[]
        for service_key,_,pipeline,key,node,endpoints,connections,_ in self.nodes:
            if node["type"]=="Input" and any(c["type"] in DURABLE_CONNECTORS for _,c,_ in endpoints):
                pending.append((service_key,f"{pipeline}/{key}"))
            for edge in connections:
                if edge.get("kind")=="data" and edge.get("from") and edge.get("to"):
                    downstream[(service_key,edge["from"])].add((service_key,edge["to"]))
        visited=set()
        while pending:
            item=pending.pop()
            if item in visited:
                continue
            visited.add(item)
            pending.extend(downstream[item])
        return visited

    def node_matches(self, selector, node, endpoints, connections, service_key,pipeline,key):
        if "types" in selector:
            return node["type"] in selector["types"]
        if "fields" in selector:
            return all(node.get(field) for field in selector["fields"])
        if "connector" in selector:
            return any(connector["type"] in selector["connector"] for _, connector, _ in endpoints)
        kind = selector.get("selector")
        if kind == "declared-calls":
            return (bool(node.get("calls")) and node.get("type") != "CallGroup") or any(endpoint.get("calls") for _,_,endpoint in endpoints)
        if kind == "async":
            return any(edge.get("delivery", {}).get("callSemantics") not in {None, "function-call"} for edge in connections)
        if kind == "external-resource":
            return node["type"] == "Sink" or node["type"] == "Input" and any(c["type"] == "Custom" for _, c, _ in endpoints)
        if kind == "at-least-once":
            return node["type"] in {"Input","Sink","Query"} and (
                any(c["type"] in DURABLE_CONNECTORS for _,c,_ in endpoints) or
                (node["type"] in {"Sink","Query"} and (service_key,f"{pipeline}/{key}") in self.durable_paths))
        if kind == "schedule":
            return any(connector["type"]=="Cron" or (connector["type"]=="Temporal" and endpoint.get("schedule")) 
                       for _,connector,endpoint in endpoints)
        if kind == "storage":
            return bool(node.get("joinStorage")) or node["type"] == "Query"
        return bool(selector.get("all"))

    def type_sources(self, definition):
        name = definition.get("name","")
        candidates = set()
        pattern = re.compile(r"`"+re.escape(name)+r"` — `([^`]+)`")
        for task in self.tasks:
            candidates.update(pattern.findall(task.get("document","")))
        if not candidates:
            candidates.update(relative for relative in self.files if compact(Path(relative).stem) == compact(name))
        for relative in sorted(candidates):
            path = self.safe_file(relative)
            if not path.is_file():
                continue
            targets = [target for target,suffixes in TARGET_SUFFIXES.items() if path.suffix in suffixes]
            if not targets:
                continue
            target = targets[0]
            text = path.read_bytes()
            syntax = Syntax(target,text,parser_for(target,self.parsers))
            declarations = syntax.declared_types()
            if target == "typescript":
                declarations.update({syntax.name(node):node for node in syntax.nodes if node.type == "interface_declaration"})
            declared = declarations.get(name)
            if declared:
                yield relative,syntax,declared

    @staticmethod
    def identifier_only(syntax,declaration):
        fields = []
        for node in walk(declaration):
            if node.type not in {"field_declaration","assignment","property_signature","public_field_definition"}:
                continue
            if node.type == "assignment" and node.child_by_field_name("type") is None:
                continue
            name = syntax.source(node.child_by_field_name("name") or node.child_by_field_name("left") or node.child_by_field_name("declarator"))
            if not name or not re.fullmatch(r"[A-Za-z_]\w*",name):
                return False
            fields.append(name)
        return len(fields)==1 and bool(re.search(r"(?:^id$|_id$|ID$|Id$)",fields[0],flags=0))

    @cached_property
    def node_map(self):
        return {(s,p,k):(n,e,c,t) for s,_,p,k,n,e,c,t in self.nodes}

    def append_implementation(self,content,excerpts,tasks):
        for task in sorted(tasks,key=lambda item:item["id"]):
            relative=task.get("implementation")
            if relative in self.source and not any(source["file"]==relative for source in excerpts):
                content.append(self.source[relative][1])
                excerpts.append(self.excerpt(relative))

    def append_node(self, content, excerpts, service_key,pipeline,key, *, implementation=False):
        entry = self.node_map.get((service_key,pipeline,key))
        if not entry:
            return []
        node,endpoints,connections,tasks=entry
        source=self.graph_excerpt(("services",service_key,"pipelines",pipeline,key))
        if source not in excerpts:
            content.append(normalize(node))
            excerpts.append(source)
        if implementation:
            self.append_implementation(content,excerpts,tasks)
        return tasks

    def append_error_path(self,content,excerpts,service_key,node):
        pending=[node.get("errorStream")]
        visited=set()
        tasks=[]
        while pending:
            key=pending.pop()
            if not key or key in visited:
                continue
            visited.add(key)
            for s,p,k in self.node_map:
                if s==service_key and k==key:
                    current=self.node_map[(s,p,k)][0]
                    if current.get("type")=="Merge":
                        continue
                    tasks.extend(self.append_node(content,excerpts,s,p,k,implementation=True))
                    pending.extend(other for (svc,_,other),(definition,*_) in self.node_map.items()
                                   if svc==s and (definition.get("source")==k or k in (definition.get("sources") or [])))
        return tasks

    def model_units(self, rule, selector):
        subject_class = rule["subject"]
        if not self.graph_path:
            return
        if subject_class == "model.node":
            for service_key, owner, pipeline, key, node, endpoints, connections, tasks in self.nodes:
                if not self.node_matches(selector,node,endpoints,connections,service_key,pipeline,key):
                    continue
                content = [normalize(node)]
                excerpts = [self.graph_excerpt(("services", service_key, "pipelines", pipeline, key))]
                dependencies = rule.get("fingerprint", [])
                related_tasks=list(tasks)
                if "edges" in dependencies or "neighbor-implementation" in dependencies:
                    for edge in connections:
                        for endpoint in (edge.get("from"),edge.get("to")):
                            if not endpoint:
                                continue
                            other_pipeline,other_key=endpoint.rsplit("/",1)
                            if (other_pipeline,other_key)==(pipeline,key):
                                continue
                            related_tasks.extend(self.append_node(content,excerpts,service_key,other_pipeline,other_key,
                                                                  implementation="neighbor-implementation" in dependencies))
                    content.append(sorted((normalize(edge) for edge in connections),key=lambda edge:json.dumps(edge,sort_keys=True)))
                    pools={edge.get("delivery",{}).get("pool") for edge in connections}
                    for pool_key,pool in self.graph.get("pools",{}).items():
                        if pool_key in pools or pool.get("name") in pools:
                            content.append(normalize(pool))
                            excerpts.append(self.graph_excerpt(("pools",pool_key)))
                if "pipeline" in dependencies:
                    for s,p,k in sorted(self.node_map):
                        if s==service_key and p==pipeline:
                            related_tasks.extend(self.append_node(content,excerpts,s,p,k,implementation=True))
                if "error-path" in dependencies:
                    related_tasks.extend(self.append_error_path(content,excerpts,service_key,node))
                if "deployment" in dependencies:
                    for relative,path in sorted(self.files.items()):
                        if relative.startswith(owner+"/helm/") and path.name in {"values.yaml","values.generated.yaml"}:
                            content.append(path.read_text(encoding="utf-8"))
                            excerpts.append(self.excerpt(relative))
                if "endpoint" in dependencies or "connector" in dependencies:
                    for connector_key, connector, endpoint in endpoints:
                        content.append(normalize({k:v for k,v in connector.items() if k != "endpoints"}))
                        content.append(normalize(endpoint))
                        excerpts.append(self.graph_excerpt(("dataConnectors", connector_key, "endpoints", node["endpoint"])))
                if "implementation" in dependencies:
                    self.append_implementation(content,excerpts,tasks)
                yield self.make_unit(rule, f"{service_key}/{pipeline}/{key}", owner, pipeline,
                    self.pipeline_ledger(owner,pipeline), content, excerpts, [t["id"] for t in related_tasks])
        elif subject_class in {"model.pipeline", "service"}:
            for service_key, service in self.graph_services.items():
                indexed = self.service_index(service)
                if not indexed:
                    continue
                owner = indexed["directory"]
                if subject_class == "service":
                    task_ids = [t["id"] for t in self.tasks if t["owner"] == owner]
                    excerpts = [self.graph_excerpt(("services",service_key))]
                    content = [normalize(service)]
                    for relative, (candidate_owner, source) in self.source.items():
                        if candidate_owner == owner and "/app/service." in relative:
                            content.append(source)
                            excerpts.append(self.excerpt(relative))
                    for relative,path in sorted(self.files.items()):
                        if not relative.startswith(owner+"/"):
                            continue
                        if ("/app/service." in relative or "/app/service_generated." in relative or "/cmd/service/main." in relative or Path(relative).name in {"main.py","main.rs","main.generated.ts"}) and path.suffix in TARGET_SUFFIXES[indexed["target"]]:
                            if not any(loc["file"]==relative for loc in excerpts):
                                content.append(path.read_text(encoding="utf-8"))
                                excerpts.append(self.excerpt(relative))
                    yield self.make_unit(rule, service_key, owner, "", f"spec/{owner}/review.md", content, excerpts, task_ids)
                    continue
                for pipeline, nodes in service.get("pipelines", {}).items():
                    if selector.get("selector") == "headless" and any(isinstance(n,dict) and (n.get("endpoint") or n.get("type") in {"Input","SubStream","Transaction"}) for n in nodes.values()):
                        continue
                    tasks = [t for t in self.tasks if any(u["service"] == indexed["key"] and u.get("pipeline") == pipeline for u in t.get("uses",[]))]
                    content=[normalize(nodes)]
                    excerpts=[self.graph_excerpt(("services",service_key,"pipelines",pipeline))]
                    if "implementation" in rule.get("fingerprint",[]):
                        self.append_implementation(content,excerpts,tasks)
                    if "edges" in rule.get("fingerprint",[]):
                        for s,p,k in self.node_map:
                            if s==service_key and p==pipeline:
                                for edge in self.node_map[(s,p,k)][2]:
                                    content.append(normalize(edge))
                    yield self.make_unit(rule, f"{service_key}/{pipeline}", owner, pipeline, self.pipeline_ledger(owner,pipeline),
                        content, excerpts, [t["id"] for t in tasks])
        elif subject_class == "model.endpoint":
            for endpoint, definitions in self.endpoints.items():
                for connector_key, connector, definition in definitions:
                    attachments = [(s,o,p,k,n,t) for s,o,p,k,n,e,c,t in self.nodes if n.get("endpoint") == endpoint]
                    owners = sorted({entry[1] for entry in attachments})
                    owner = owners[0] if len(owners)==1 else ""
                    excerpts = [self.graph_excerpt(("dataConnectors",connector_key,"endpoints",endpoint))]
                    content = [normalize(definition), normalize({k:v for k,v in connector.items() if k!="endpoints"})]
                    task_ids = []
                    for service_key,_,pipeline,key,node,tasks in attachments:
                        content.append(normalize(node))
                        excerpts.append(self.graph_excerpt(("services",service_key,"pipelines",pipeline,key)))
                        task_ids.extend(t["id"] for t in tasks)
                    yield self.make_unit(rule, f"{connector_key}/{endpoint}", owner, "", f"spec/{owner}/review.md" if owner else "spec/review.md",content,excerpts,task_ids)
        else:
            group = "types" if subject_class == "model.type" else "modules"
            for key, definition in self.graph.get(group,{}).items():
                if "types" in selector and definition.get("type") not in selector["types"]:
                    continue
                content = [normalize(definition)]
                excerpts = [self.graph_excerpt((group,key))]
                if group == "types":
                    sources = list(self.type_sources(definition))
                    if selector.get("selector") == "identifier-only":
                        if not sources or not all(self.identifier_only(syntax,declared) for _,syntax,declared in sources):
                            continue
                    for relative,syntax,declared in sources:
                        content.append(syntax.source(declared))
                        excerpts.append(self.excerpt(relative,declared.start_point.row+1,declared.end_point.row+1))
                yield self.make_unit(rule, f"{group}/{key}", "", "", "spec/review.md",content,excerpts)

    def units(self, *, rule_id=None, owner=None, task=None, subject=None, review_tasks=()):
        all_units = []
        review_tasks = set(review_tasks) | {task, subject}
        for rule in self.rules.values():
            if rule_id and rule["id"] != rule_id:
                continue
            selector = rule.get("candidates")
            if not isinstance(selector,dict) or "blocked" in selector:
                continue
            if "changed" in selector:
                candidates = (self.related_test_units(rule, review_tasks) if selector["changed"] == "related-tests"
                              else self.described_behaviour_units(rule, review_tasks))
            else:
                candidates = self.code_units(rule, selector["code"]) if "code" in selector else self.model_units(rule, selector["model"])
            all_units.extend(unit for unit in candidates if (not owner or unit["owner"] == owner) and (not task or task in unit["tasks"]) and (not subject or unit["subject"]==subject))
        order = {item["id"]: i for i,item in enumerate(self.tasks)}
        return sorted(all_units, key=lambda u:(u["owner"],u["pipeline"],min((order.get(t,len(order)) for t in u["tasks"]),default=len(order)),u["subject"],u["rule"]))

    @staticmethod
    def item_view(unit):
        if unit is None:
            return None
        result={key:value for key,value in unit.items() if key!="tasks"}
        result["taskCount"]=len(unit["tasks"])
        return result

    def summaries(self, units):
        grouped = defaultdict(Counter)
        for unit in units:
            grouped[unit["rule"]][unit["state"]] += 1
        summaries = {}
        for code, rule in self.rules.items():
            counts = grouped[code]
            selector = rule.get("candidates")
            if selector == "none":
                status = "gated"
            elif not selector or "blocked" in selector:
                status = "unverified"
            elif not counts:
                status = "not_applicable" if self.graph_path or "code" in selector or "changed" in selector else "unverified"
            elif counts["finding"] or counts["not_found"]:
                status = "violation"
            elif counts["unanswered"] or counts["stale"] or counts["blocked"]:
                status = "review_required"
            else:
                status = "passed"
            summaries[code] = {"status":status,"counts":dict(counts),"total":sum(counts.values())}
            if status == "gated":
                summaries[code]["gate"] = rule["gate"]
            if status == "unverified" and isinstance(selector,dict):
                summaries[code]["reason"] = selector.get("blocked","missing graph")
        return summaries

    def answer_many(self, answers):
        # The same dynamically issued snapshot is used for a rule-major batch.
        units = {(u["rule"],u["subject"]):u for u in self.units(review_tasks={answer["subject"] for answer in answers})}
        return [self.answer(answer,units) for answer in answers]

    def answer(self, answer, units=None):
        if units is None:
            unit = next(iter(self.units(rule_id=answer["rule"], subject=answer["subject"])), None)
        else:
            unit = units.get((answer["rule"],answer["subject"]))
        if unit is None:
            raise ValueError("Unknown or no longer applicable review subject")
        if any(answer.get(key) != unit[key] for key in ("subject_fingerprint","rule_fingerprint")):
            raise ValueError("Review unit changed; obtain the current unit before answering")
        verdict = answer["verdict"]
        citations = answer.get("cite", [])
        note = answer.get("note", "")
        if not isinstance(note,str) or not isinstance(citations,list):
            raise ValueError("Invalid review answer payload")
        if verdict not in VERDICTS:
            raise ValueError("Unknown review verdict")
        if verdict == "ok" and len(citations) < unit["evidence"]["cite"]:
            raise ValueError("Insufficient citations for an ok verdict")
        if verdict == "ok" and unit["evidence"].get("note") and not note.strip():
            raise ValueError("This review needs a note")
        if verdict == "finding" and (not citations or not note.strip()):
            raise ValueError("A finding needs a citation and a note")
        if verdict == "blocked" and not note.strip():
            raise ValueError("A blocked verdict needs a note")
        if verdict == "not_found" and citations:
            raise ValueError("not_found carries no citation")
        if len({(c["file"],c["line"],c["fragment"]) for c in citations}) != len(citations):
            raise ValueError("Duplicate citations")
        if not self.audit(citations):
            raise ValueError("Citation fragment does not resolve at the cited line")
        if verdict in {"ok", "finding"} and code_evidence(citations, unit["sources"]) < unit["evidence"].get("codeCite", 0):
            raise ValueError("Review requires a citation to issued implementation code")
        if citations and not any(in_sources(c, unit["sources"]) for c in citations):
            raise ValueError("At least one citation must refer to the issued review subject")
        if any("\n" in c["file"] or "`" in c["file"] for c in citations) or "\n" in note:
            raise ValueError("Review fields must fit on one ledger line")
        evidence = " / ".join(f'`{c["file"]}:{c["line"]}` {json.dumps(c["fragment"],ensure_ascii=False)}' for c in citations)
        if note:
            evidence += (" — " if evidence else "") + json.dumps(note,ensure_ascii=False)
        path = self.safe_file(unit["ledger"])
        single = path.name.startswith("review-")
        subject_field = "" if single else f'`{unit["subject"]}` — '
        line = f'- [x] {unit["rule"]} — {subject_field}{verdict} — {evidence} — `subject:{unit["subject_fingerprint"]} rule:{unit["rule_fingerprint"]}`' 
        path.parent.mkdir(parents=True,exist_ok=True)
        fd = os.open(path.parent,os.O_RDONLY)
        try:
            fcntl.flock(fd,fcntl.LOCK_EX)
            original = path.read_text(encoding="utf-8") if path.is_file() else ""
            if not original:
                original = f'# Review: {path.stem.removeprefix("review-")}\n\n'
                if single:
                    task = next((t for t in self.tasks if t["id"] == unit["subject"]),None)
                    if task:
                        original = f'# Review: {task["name"]}\n\n| Field | Value |\n|-------|-------|\n| Task | `{Path(task["path"]).name}` |\n| Subject | `{task["implementation"]}` |\n| Identity | `{unit["subject"]}` |\n\n'
                    else:
                        raise ValueError("Task review ledger has no task identity")
            rows = original.splitlines()
            for i, row in enumerate(rows):
                match = REVIEW_LINE.fullmatch(row)
                if match and match["rule"] == unit["rule"] and (match["subject"] == f'`{unit["subject"]}`' or (single and match["subject"] is None)):
                    rows[i] = line
                    break
            else:
                rows.append(line)
            write_ledger(path, "\n".join(rows)+"\n")
        finally:
            os.close(fd)
        result = {"subject":unit["subject"],"rule":unit["rule"],"verdict":verdict,"ledger":unit["ledger"]}
        if verdict in {"finding","not_found"}:
            result["guidance"] = self.rules[unit["rule"]]["guidance"]
        return result
