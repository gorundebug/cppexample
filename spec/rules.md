# Implementation Rules

Follow `spec/implementation-order.md` and the implementation order in each service and pipeline.

These rules apply to every `spec/*/*/task-*.md`. The generated graph and transport
contracts are the source of truth; business implementations and their tests are
user-owned extension points.

## Project invariants

- Project root: `example/`
- Graph: `example/graph/example.generated.yaml`
- Never edit a file whose name contains `generated`; those files are replaced
  during project merge.
- Never change generated signatures, topology wiring, IDs, config keys, or
  transport contracts in order to make an implementation easier.
- Change `.proto`/OpenAPI source and regenerate; never patch generated bindings.
- Preserve the message/stream context received from the framework.
- Each stream and endpoint use has its own maker and instance, even when
  several nodes reference the same business function. The maker receives the
  supplied context, concrete typed stream/endpoint configuration, environment
  and typed nullable Dependencies. Share state only through explicit dependencies.
- Operator configuration, metrics and tracing remain local to each stream.
- Do not keep mutable per-request state in function objects: shared instances
  may process requests concurrently.
- Identify the affected tasks in `spec`; complete the connected implementation
  and then record their checklist and successful verification evidence.
- Run `make architecture-check` before completion. The generated
  `scripts/architecture-rules.generated.json` is the authoritative rule catalog.
- Review the applicable units after implementation. Run `make architecture-check
  ARCHITECTURE_CHECK_ARGS="--review-queue --task <stable task ID>"`; submit the
  issued subject and rule fingerprints, verdict, exact file/line/fragment citations
  and optional note as JSON to `--review-answer -` through stdin, or use the
  MCP review tools. Findings identify the guidance to read; stale and unanswered
  subjects are still open. Keep the Markdown review records beside the tasks.
  See `make architecture-check ARCHITECTURE_CHECK_ARGS=--help` for task verification.

## Tests

| Kind | What it needs | Command |
|------|---------------|---------|
| Fast | nothing outside the process | `make test`, for every task |
| Integration | a real database, broker, storage or service | `make integration-test`, once for a finished group of tasks |
| Manual | special hardware, a paid service or a large cluster | its own make target |

- The generated tests call a function in the order of the runtime, through the test
  modules of the SDK: `teststreams`, `testhttpsource`, `testhttpsink`,
  `testgrpcsource`, `testgrpcsink`. Replace the TODO values and expectations, add
  cases, then remove the skip "not yet implemented". Do not write own fakes for
  what these modules already provide.
- An integration test is marked in its file, so that `make test` leaves it out.
  The section of each language below says how.
- Integration tests run from a project target that starts what they need and
  removes it afterwards. Add the target to the root `Makefile` after the include
  and attach it to the standard command: `integration-test: my-database-test`.
- An integration test fails when its database or service is missing. It never
  skips itself: a skipped test looks like a passed one.
- Run the tests of such a target through `bash scripts/no-skipped-tests.generated.sh
  <command>`: it fails when a test was skipped or no test ran. Go needs `-v`.
- List every manual test and check script in `spec/manual-tests.md`, one line each:
  ``- `path/to/test` — reason — `make target` ``.
- When behaviour changes, change its existing test instead of adding a second
  one beside it. When behaviour is removed, delete its tests.
- When a test fails, first decide whether the code or the test is wrong. Change
  the expectation only if the requirement changed.
- `make architecture-check` reports tests that no command runs and tests that
  skip themselves. It asks to review the related tests of every changed function.

## Services

| Service | Language | Directory |
|---------|----------|-----------|
| `Analytics Service` | `C++/userver` | `analyticsservice/` |
| `Automation Service` | `Go` | `automationservice/` |
| `Inventory Service` | `C++/userver` | `inventoryservice/` |
| `Order Service` | `C++/userver` | `orderservice/` |


## Go rules

- Business functions are structs implementing the generated servicelib
  interfaces. Keep their generated method signatures.
- Pass the received `context.Context` to collectors, senders and callbacks.
  `context.Background()` and `context.TODO()` are forbidden in business paths.
- Makers may perform asynchronous initialization. Generated initializer groups
  run them through `errgroup`; they must honor cancellation and must not detach
  initialization work from the group.
- Preserve generated maker parameters and their order: cancellable group
  context, concrete typed stream/endpoint config, runtime environment and the
  typed `*FunctionNameDependencies` for business functions and endpoint handlers. Default wrappers pass `nil`;
  application wrappers pass populated dependencies to the same maker. Validate
  required dependencies there and construct the function there, not in a separate
  constructor beside a maker stub. Name SubStream fields after their model names;
  infrastructure makers additionally receive their typed configuration. Runtime-owned router, handler
  or owner values are additional explicit typed arguments where required;
  makers must not recover these inputs from globals.
- Never lose the cause of a failure. When you return or raise an error from
  another call, wrap the original one and say what was being done:
  `fmt.Errorf("load order %s: %w", id, err)`, with `%w` and not `%v`.
  Do not replace it with a new general message, turn it into text, or ignore it.
  A public response may hide the details, but log the complete error first.
- Use generated `Makefile` targets:
  - regenerate: `make gen`
  - build: `make build`
  - test: `make test`
  - lint: `make lint`
- Implement generated `*_test.go` files.
- Integration tests: put `//go:build integration` in the first line of the file and
  run them with `go test -tags=integration`.
- Import the public transformation API expected by the generated stub; do not
  bypass it by manually wiring runtime internals.



## C++/userver rules

- Function objects must satisfy the concepts checked by generated stream
  construction. Keep the exact `operator()`/handler method surface in the
  generated user-owned header.
- Treat `servicelib::MessageContext` as request/message metadata and propagate
  it through collectors. Respect `Payload<T>` ownership; do not retain borrowed
  references beyond a synchronous call.
- Never lose the cause of a failure. When you return or raise an error from
  another call, wrap the original one and say what was being done:
  `std::throw_with_nested(std::runtime_error("load order " + id))` inside `catch`.
  Do not replace it with a new general message, turn it into text, or ignore it.
  A public response may hide the details, but log the complete error first.
- C++ builds and tests are Docker-canonical:
  - build: `make build`
  - test: `make test`
  - lint: `make lint`
- Regenerate protobuf/OpenAPI bindings through the generated CMake/Docker
  workflow, never by invoking `protoc` or runtime-specific generators manually.
- Implement the adjacent `*_test.cpp` file with userver `utest`.
- Keep userver component registration and static/dynamic config integration
  exactly as generated.
- Makers return userver `TaskWithResult` and run on the configured userver task
  processor. Do not replace that boundary with `std::async`, native threads or
  a private executor.
- Do not modify `*_generated.hpp`, `*_generated.cpp`, generated protobuf, or
  generated OpenAPI sources.
- Add your own test files to the build in `<service>/tests.cmake`: the generated
  CMake file includes it, and a merge never touches it.
- Integration tests: name the file `*_integration_test.cpp`, give its CTest target the
  label `integration` and run it with `ctest -L integration`.











## Temporal Workflow determinism

- A function reached from a `temporalExecutionType: Workflow` endpoint is
  replayed by Temporal. It must be deterministic even when the same code is
  also reachable from an ordinary process-side endpoint.
- Do not perform network or filesystem I/O, read process environment or wall
  clocks, generate unrestricted random values, access process-side stores, or
  start native threads, executors, goroutines, asyncio tasks, or detached
  promises from Workflow business code.
- Use the existing generated graph APIs. `Delay` selects the official Temporal
  Workflow timer automatically; `TaskPool` and `PriorityTaskPool` select the
  generated deterministic workflow-local schedulers.
- Emit logs, metrics and traces only through the framework interfaces supplied
  to the Workflow. They are backed by the official replay-safe SDK APIs; never
  call process exporters from Workflow code.
- Go Workflow code must pass the generated `golang-workflowcheck` target.
  Python Workflows run in the official default sandbox. TypeScript Workflows
  are bundled by the official SDK, but deterministic user code remains the
  author's responsibility.


## Endpoint and serialization rules

- External request/response types belong to protobuf/OpenAPI contracts.
- Internal stream types belong to the language backend's model package.
- Convert between external and internal types in endpoint handlers.
- Add serialization only where data crosses a process/storage boundary.
- The task of an HTTP or gRPC Input contains a `Call example`. Complete the
  command, run it against the running project and record the response there.
  `make architecture-check` does not accept the task without it.

## Priority of truth

1. Current task file.
2. Graph definition.
3. `.proto`/OpenAPI source contracts.
4. Generated type signatures.
5. servicelib runtime semantics for the selected language.