"""Language-local syntax checks; no full semantic or interprocedural analysis is implied."""
from __future__ import annotations

import importlib
import re

GRAMMARS = {
    "golang": ("tree_sitter_go", "language"),
    "python": ("tree_sitter_python", "language"),
    "typescript": ("tree_sitter_typescript", "language_typescript"),
    "rust": ("tree_sitter_rust", "language"),
    "cppCoro": ("tree_sitter_cpp", "language"),
    "cppUserver": ("tree_sitter_cpp", "language"),
}

class Syntax:
    def __init__(self, target: str, text: bytes, parser):
        self.target = target
        self.text = text
        self.root = parser.parse(text).root_node
        self.nodes = list(walk(self.root))
        self.imports: dict[str, str] = {}
        self._imports()

    def source(self, node) -> str:
        return self.text[node.start_byte:node.end_byte].decode("utf-8", errors="replace") if node else ""

    def has_unresolved_syntax(self) -> bool:
        if not self.root.has_error:
            return False
        for node in self.nodes:
            if not (node.is_error or node.is_missing):
                continue
            # tree-sitter-cpp 0.23.4 misparses the standard C++ default
            # argument `T value = {}` as a compound literal missing its type.
            parent = node.parent
            if (self.target.startswith("cpp") and node.is_missing and node.type == "type_identifier"
                    and parent is not None and parent.type == "compound_literal_expression"
                    and self.source(parent).strip() == "{}" and parent.parent is not None
                    and parent.parent.type == "optional_parameter_declaration"):
                continue
            return True
        return False

    def name(self, node) -> str:
        return self.source(node.child_by_field_name("name"))

    def _imports(self):
        for node in self.nodes:
            if self.target == "golang" and node.type == "import_spec":
                path = self.source(node.child_by_field_name("path")).strip('"`')
                alias = self.name(node) or path.rsplit("/", 1)[-1]
                self.imports[alias] = path
            elif self.target == "python" and node.type in {"import_from_statement", "import_statement"}:
                module = self.source(node.child_by_field_name("module_name"))
                for entry in node.children_by_field_name("name"):
                    name = self.source(entry.child_by_field_name("name")) if entry.type == "aliased_import" else self.source(entry)
                    alias = self.source(entry.child_by_field_name("alias")) if entry.type == "aliased_import" else name.split(".")[0]
                    self.imports[alias] = f"{module}.{name}" if module else name
            elif self.target == "typescript" and node.type == "import_statement":
                module = self.source(node.child_by_field_name("source")).strip("\"'")
                for child in walk(node):
                    if child.type == "import_clause":
                        default = next((entry for entry in child.named_children if entry.type == "identifier"), None)
                        if default is not None:
                            self.imports[self.source(default)] = module
                    elif child.type == "import_specifier":
                        name = self.name(child)
                        alias = self.source(child.child_by_field_name("alias")) or name
                        self.imports[alias] = f"{module}.{name}"
                    elif child.type == "namespace_import":
                        if child.named_children:
                            self.imports[self.source(child.named_children[-1])] = module
            elif self.target == "rust" and node.type == "use_declaration":
                self._rust_use(node.child_by_field_name("argument"), "")
            elif self.target.startswith("cpp") and node.type == "using_declaration":
                qualified = next((child for child in node.named_children if child.type == "qualified_identifier"), None)
                if qualified:
                    name = self.source(qualified)
                    self.imports[name.rsplit("::", 1)[-1]] = name

    def _rust_use(self, node, prefix: str):
        if node is None:
            return
        if node.type == "scoped_use_list":
            path = self.source(node.child_by_field_name("path"))
            self._rust_use(node.child_by_field_name("list"), prefix + path + "::")
        elif node.type == "use_list":
            for child in node.named_children:
                self._rust_use(child, prefix)
        elif node.type == "use_as_clause":
            self.imports[self.source(node.child_by_field_name("alias"))] = prefix + self.source(node.child_by_field_name("path"))
        elif node.type in {"scoped_identifier", "identifier"}:
            path = self.source(node)
            self.imports[path.rsplit("::", 1)[-1]] = prefix + path

    def canonical(self, node) -> str:
        value = re.sub(r"\s+", "", self.source(node))
        head = re.split(r"\.|::|->", value, maxsplit=1)[0]
        if head in self.imports:
            return self.imports[head] + value[len(head):]
        return value

    def declared_types(self) -> dict[str, object]:
        declarations = {"type_spec", "class_definition", "class_declaration", "struct_item", "struct_specifier", "class_specifier"}
        return {self.name(node): node for node in self.nodes if node.type in declarations and self.name(node)}

    def aliases(self) -> dict[str, object]:
        alias_types = {"type_alias", "type_alias_declaration", "type_item", "alias_declaration"}
        result = {self.name(node): node for node in self.nodes if node.type in alias_types and self.name(node)}
        if self.target == "python":
            for node in self.nodes:
                if node.type == "assignment" and node.parent.type == "expression_statement" and node.parent.parent.type == "module":
                    left = node.child_by_field_name("left")
                    right = node.child_by_field_name("right")
                    if left and left.type == "identifier" and right and right.type in {"identifier", "attribute", "subscript"}:
                        result[self.source(left)] = node
        if self.target.startswith("cpp"):
            for node in self.nodes:
                if node.type == "type_definition":
                    name = self.source(node.child_by_field_name("declarator"))
                    if name:
                        result[name] = node
        return result

    def functions(self) -> set[str]:
        declarations = {"function_definition", "function_declaration", "function_item", "method_declaration", "method_definition"}
        result = {self.name(node) for node in self.nodes if node.type in declarations and self.name(node)}
        if self.target.startswith("cpp"):
            for node in self.nodes:
                if node.type == "function_declarator":
                    name = node.child_by_field_name("declarator")
                    if name:
                        result.add(self.source(name).rsplit("::", 1)[-1])
        return result

    def owned_methods(self, owner: str) -> set[str]:
        if self.target == "golang":
            return {self.name(node) for node in self.nodes if node.type == "method_declaration" and
                    any(child.type == "type_identifier" and self.source(child) == owner for child in walk(node.child_by_field_name("receiver")))}
        if self.target == "rust":
            return {self.name(method) for node in self.nodes if node.type == "impl_item" and self.source(node.child_by_field_name("type")) == owner
                    for method in walk(node.child_by_field_name("body")) if method.type == "function_item"}
        declaration = self.declared_types().get(owner)
        if declaration is None:
            return set()
        body = declaration.child_by_field_name("body")
        if self.target.startswith("cpp"):
            return {self.source(node.child_by_field_name("declarator")).rsplit("::", 1)[-1]
                    for node in walk(body) if node.type == "function_declarator"}
        return {self.name(node) for node in walk(body) if node.type in {"function_definition", "method_definition"}}

    def calls(self):
        for node in self.nodes:
            if node.type in {"call", "call_expression"}:
                yield node, self.canonical(node.child_by_field_name("function")), node.child_by_field_name("arguments")
            elif node.type == "new_expression":
                yield node, self.canonical(node.child_by_field_name("constructor")), node.child_by_field_name("arguments")
            elif self.target.startswith("cpp") and node.type == "compound_literal_expression":
                yield node, self.canonical(node.child_by_field_name("type")), node.child_by_field_name("value")

    def enclosing_function(self, node) -> str:
        while node:
            if node.type in {"function_definition", "function_declaration", "method_declaration", "method_definition", "function_item"}:
                if self.target.startswith("cpp"):
                    for child in walk(node.child_by_field_name("declarator")):
                        if child.type == "function_declarator":
                            return self.source(child.child_by_field_name("declarator")).rsplit("::", 1)[-1]
                return self.name(node)
            node = node.parent
        return ""


def walk(node):
    if node is None:
        return
    stack = [node]
    while stack:
        current = stack.pop()
        yield current
        stack.extend(reversed(current.named_children))


def parser_for(target: str, cache: dict):
    if target not in cache:
        from tree_sitter import Language, Parser
        module, factory = GRAMMARS[target]
        cache[target] = Parser(Language(getattr(importlib.import_module(module), factory)()))
    return cache[target]


def is_root_context(syntax: Syntax, node, call: str, args, source: bool) -> bool:
    # Source start is an ingress boundary, which creates a new message context.
    # Business execution and maker code must preserve its received context.
    if syntax.target == "golang":
        return call in {"context.Background", "context.TODO"}
    if source and syntax.enclosing_function(node).lower() in {"start", "produce", "run"}:
        return False
    if syntax.target == "python":
        return call.startswith("pyservicelib_gorundebug.") and call.rsplit(".", 1)[-1] in {"Context", "default_context"}
    if syntax.target == "typescript":
        return call.startswith("@gorundebug/tsservicelib") and (
            call.endswith(".Context.background") or call.endswith(".MessageContext.background") or
            (call.endswith((".Context", ".MessageContext")) and args is not None and not args.named_children))
    if syntax.target == "rust":
        return call.startswith("servicelib::") and call.endswith(("MessageContext::new", "MessageContext::default"))
    if syntax.target.startswith("cpp"):
        return call in {"servicelib::MessageContext", "servicelib::Context"} and args is not None and not args.named_children
    return False


BROKER_IMPORTS = {
    "kafka": ("github.com/IBM/sarama", "github.com/Shopify/sarama", "kafka-python", "kafka", "confluent_kafka", "kafkajs", "rdkafka", "RdKafka::", "userver::kafka::"),
    "nats": ("github.com/nats-io/nats.go", "nats", "NATS::", "natsConnection"),
    "pulsar": ("github.com/apache/pulsar-client-go", "pulsar", "pulsar-client", "pulsar::"),
    "rabbitmq": ("github.com/Azure/go-amqp", "amqp", "rhea", "rabbitmq", "lapin", "proton::"),
    "redisstreams": ("github.com/redis/go-redis", "redis", "redis::", "sw::redis::", "userver::storages::redis::"),
}
OBSOLETE_CONFIG = {"RuntimeConfig", "ServiceContext", "ServiceConfig", "GetConfig", "GetProperty", "runtimeConfig", "serviceContext",
                   "serviceConfig", "getConfig", "getProperty", "runtime_config", "service_context", "service_config", "get_config", "get_property"}


def possible_broker(call: str, transports: set[str]) -> str | None:
    for protocol, prefixes in BROKER_IMPORTS.items():
        if protocol not in transports and not (protocol == "nats" and "jetstream" in transports):
            continue
        if any(call.startswith(prefix) for prefix in prefixes):
            return protocol
    return None


def scaffold_placeholders(syntax: Syntax, name: str):
    for node in syntax.nodes:
        if node.type not in {"comment", "raise_statement", "throw_statement", "throw_expression", "macro_invocation"}:
            continue
        text = syntax.source(node)
        if node.type == "comment" and "TODO: Need to be implemented" in text:
            yield node, "Generated implementation TODO remains"
        elif node.type in {"raise_statement", "throw_statement", "throw_expression", "macro_invocation"}:
            if ("NotImplementedError" in text or "unimplemented!" in text or "logic_error" in text or "new Error" in text or "todo!" in text) and (
                f"Implement {name}" in text or f"{name} is not implemented" in text or "Implement test" in text
            ):
                yield node, "Generated unimplemented body remains"


# The reason that a generated test gives for its skip.
UNIMPLEMENTED_TEST = "not yet implemented"


def scaffold_test(syntax: Syntax):
    if syntax.target == "golang":
        for node, call, args in syntax.calls():
            if call.endswith(".Skip") and UNIMPLEMENTED_TEST in syntax.source(args):
                yield node, "Generated test still skips unimplemented behaviour"
    elif syntax.target.startswith("cpp"):
        for node in syntax.nodes:
            if node.type in {"expression_statement", "binary_expression"} and "GTEST_SKIP()" in syntax.source(node) and (
                UNIMPLEMENTED_TEST in syntax.source(node) or "TODO: add behavior assertions" in syntax.source(node)):
                yield node, "Generated test still skips behaviour assertions"
                break
    elif syntax.target == "rust":
        for node in syntax.nodes:
            if node.type == "attribute_item" and "ignore" in syntax.source(node) and UNIMPLEMENTED_TEST in syntax.source(node):
                yield node, "Generated test still skips unimplemented behaviour"
    elif syntax.target == "python":
        for node, call, args in syntax.calls():
            if call.endswith(".skip") and UNIMPLEMENTED_TEST in syntax.source(args):
                yield node, "Generated test still skips unimplemented behaviour"
        assertions = [node for node in syntax.nodes if node.type == "assert_statement"]
        if assertions and all(re.match(r"assert\s+callable\(", syntax.source(node)) for node in assertions):
            yield assertions[0], "Generated test checks callable shape only"
    elif syntax.target == "typescript":
        assertions = [(node, args) for node, call, args in syntax.calls() if call.startswith("node:assert/strict.")]
        for node, call, args in syntax.calls():
            if call not in {"node:test", "node:test.test"} or not args or not args.named_children:
                continue
            if len(args.named_children) > 2 and UNIMPLEMENTED_TEST in syntax.source(args.named_children[1]):
                yield node, "Generated test still skips unimplemented behaviour"
                continue
            title = syntax.source(args.named_children[0])
            checks = [(assertion, parameters) for assertion, parameters in assertions
                      if node.start_byte <= assertion.start_byte and assertion.end_byte <= node.end_byte]
            shape_only = checks and all("typeof " in syntax.source(parameters) and re.search(r'["\']function["\']', syntax.source(parameters)) for _, parameters in checks)
            if shape_only or (not checks and "exposes its canonical function contract" in title):
                yield node, "Generated test checks callable shape only" if checks else "Generated test has no behaviour assertions"


def has_rust_inline_test(syntax: Syntax) -> bool:
    # Rust tasks explicitly require #[cfg(test)] coverage in the implementation
    # module. Verify the test attribute, while leaving its assertions for review.
    return any(node.type == "attribute_item" and re.match(r"#\[(?:[A-Za-z_]\w*::)*test(?:\(.*\))?\]", syntax.source(node))
               for node in syntax.nodes)


def dependency_conflict(syntax: Syntax, task: dict):
    # Detect the narrow case where the maker returns a real object for absent
    # Dependencies but subsequently rejects a missing field on present ones.
    candidates = []
    for node in syntax.nodes:
        if node.type not in {"if_statement", "if_expression"} or syntax.enclosing_function(node) != task.get("maker"):
            continue
        condition = syntax.source(node.child_by_field_name("condition"))
        consequence = node.child_by_field_name("consequence") or node.child_by_field_name("body")
        if not consequence:
            continue
        body = syntax.source(consequence)
        if not re.search(r"\b(?:dep|deps|dependencies)\b", condition, re.I):
            continue
        has_field = re.search(r"\b(?:dep|deps|dependencies)\s*(?:\.|->)\s*\w+", condition, re.I)
        missing = re.search(r"\b(?:nil|null|None|is_none|undefined)\b|!\s*(?:dep|deps|dependencies)\b", condition, re.I)
        if not missing:
            continue
        if not has_field and re.search(r"\b(?:return|co_return)\b[^;\n]*" + re.escape(task["name"]), body) and (
            syntax.target != "golang" or re.search(r",\s*nil\b", body)
        ) and not re.search(r"\b(?:throw|raise|Err)\b", body):
            candidates.append(("accepts-missing", node))
        if has_field and re.search(r"\b(?:Err|Error|ErrNotConfigured|raise|throw|return\s+nil\s*,)\b", body):
            candidates.append(("rejects-field", node))
    if any(kind == "rejects-field" for kind, _ in candidates):
        for kind, node in candidates:
            if kind == "accepts-missing":
                yield node


def go_struct_violations(syntax: Syntax):
    declarations = syntax.declared_types()
    known = {name for name, node in declarations.items() if node.type == "type_spec" and
             (typ := node.child_by_field_name("type")) is not None and typ.type == "struct_type"}
    for node in syntax.nodes:
        if node.type != "composite_literal":
            continue
        body = node.child_by_field_name("body")
        typ = syntax.source(node.child_by_field_name("type"))
        if not body or not body.named_children:
            continue
        elements = body.named_children
        keys = [element.child_by_field_name("key") for element in elements if element.type == "keyed_element"]
        if typ in known and len(keys) != len(elements):
            yield node, "Local struct literal uses positional fields"
        elif (typ in known or (keys and all(key and key.type in {"identifier", "field_identifier", "literal_element"} and re.fullmatch(r"[A-Za-z_]\w*", syntax.source(key)) for key in keys))) and (
            any(element.start_point.row == node.start_point.row for element in elements) or
            len({element.start_point.row for element in elements}) != len(elements)
        ):
            yield node, "Non-empty struct literal fields must be on separate lines"


def go_maker_documentation_violations(syntax):
    for node in syntax.nodes:
        if node.type not in {"type_declaration", "type_spec"}:
            continue
        comments = []
        previous = node.prev_named_sibling
        start_row = node.start_point.row
        while previous and previous.type == "comment" and previous.end_point.row + 1 == start_row:
            comments.append(syntax.source(previous))
            start_row = previous.start_point.row
            previous = previous.prev_named_sibling
        if comments and re.match(r"(?:/\*|//)\s*Make[A-Za-z_]\w*\b", comments[-1]):
            yield node


def in_rust_test_module(syntax: Syntax, node) -> bool:
    # Rust keeps unit tests in the implementation file. They create their own
    # context, configuration and clients.
    while syntax.target == "rust" and node:
        if node.type == "mod_item":
            previous = node.prev_named_sibling
            while previous and previous.type in {"attribute_item", "line_comment", "block_comment"}:
                if re.sub(r"\s", "", syntax.source(previous)) == "#[cfg(test)]":
                    return True
                previous = previous.prev_named_sibling
        node = node.parent
    return False


def scan_task(report, task: dict, syntax: Syntax, transports: set[str], workflow: bool, completing: bool = False):
    file = task["implementation"]
    aliases = syntax.aliases()
    declarations = syntax.declared_types()
    report.check("SA-MAKER-001", "SA-MAKER-002", "SA-CONTEXT-001", "SA-CONFIG-001", "SA-TRANSPORT-001")
    name = task["name"]
    if name in aliases:
        node = aliases[name]
        report.issue("SA-MAKER-001", f"Business function {name} is defined as an alias", file=file,
                     line=node.start_point.row + 1, task=task)
    elif name not in declarations:
        report.issue("SA-MAKER-002", f"Concrete business function {name} was not found", file=file, task=task)
    if name in declarations and task.get("role") == "operator":
        methods = {"map": "map", "filter": "filter", "process": "process", "flatMap": "flatMap", "keyBy": "keyBy", "case": "buildSwitch", "join": "join", "statement": "buildQuery", "callGroup": "results"}
        expected = methods.get(task.get("operator"))
        if expected:
            if syntax.target == "golang":
                expected = expected[0].upper() + expected[1:]
            elif syntax.target.startswith("cpp"):
                expected = expected if task.get("operator") == "statement" else "operator()"
            elif syntax.target == "python" and task.get("operator") == "flatMap":
                expected = "flatmap"
            elif syntax.target == "rust" and task.get("operator") == "case":
                expected = "select"
            elif syntax.target in {"rust", "python"}:
                expected = re.sub(r"([a-z])([A-Z])", r"\1_\2", expected).lower()
            if expected not in syntax.owned_methods(name):
                report.issue("SA-MAKER-001", f"Review whether {name} has its own {expected} method; it was not found in the primary implementation file",
                             file=file, task=task, severity="warning")
    if task.get("maker") and task["maker"] not in syntax.functions():
        report.issue("SA-MAKER-002", f"Required maker {task['maker']} was not found", file=file, task=task)
    for node, call, args in syntax.calls():
        if in_rust_test_module(syntax, node):
            continue
        line = node.start_point.row + 1
        if is_root_context(syntax, node, call, args, task.get("role") == "source"):
            report.issue("SA-CONTEXT-001", f"Possible replacement root context: {call}", file=file, line=line, task=task)
        last = re.split(r"\.|::|->", call)[-1]
        if last in OBSOLETE_CONFIG:
            report.issue("SA-CONFIG-001", f"Review obsolete or untyped configuration access: {call}", file=file, line=line, task=task)
        broker = possible_broker(call, transports)
        if broker and task.get("protocol") not in {broker, "jetstream" if broker == "nats" else broker}:
            report.issue("SA-TRANSPORT-001", f"Review direct {broker} API call {call} outside its modeled native endpoint",
                         file=file, line=line, task=task)
        if workflow and nondeterministic(call):
            report.issue("SA-TEMPORAL-001", f"Possible nondeterministic Workflow operation: {call}", file=file, line=line, task=task)
    report.check("SA-TASK-005", "SA-MAKER-004")
    for node, message in scaffold_placeholders(syntax, name):
        report.issue("SA-TASK-005", message, file=file, line=node.start_point.row + 1, task=task,
                     severity="error" if completing else "warning")
    for node in dependency_conflict(syntax, task):
        report.issue("SA-MAKER-004", "Maker accepts missing dependencies but rejects a missing field when dependencies are supplied", file=file,
                     line=node.start_point.row + 1, task=task)
    if syntax.target == "golang":
        report.check("SA-GO-STYLE-001", "SA-MAKER-007")
        for node in go_maker_documentation_violations(syntax):
            report.issue("SA-MAKER-007", "Maker documentation is attached to a type declaration; move it above the maker function", file=file, line=node.start_point.row + 1, task=task)
        for node, message in go_struct_violations(syntax):
            report.issue("SA-GO-STYLE-001", message, file=file, line=node.start_point.row + 1, task=task)
    if workflow:
        report.check("SA-TEMPORAL-001")


def nondeterministic(call: str) -> bool:
    return call in {"time.Now", "time.Sleep", "os.Getenv", "os.ReadFile", "os.Open", "datetime.datetime.now", "datetime.now",
                    "time.time", "time.sleep", "random.random", "Date.now", "Math.random", "std::time::SystemTime::now",
                    "std::chrono::system_clock::now", "std::thread::spawn"} or call.startswith(("net/http.", "requests.", "httpx.", "os.environ."))


