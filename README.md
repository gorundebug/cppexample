# Example

Generated ServiceLib project. The root is a development workspace and an
orchestration layer; every service directory owns its build, Docker and
debugging commands and can be packaged or checked out independently.

## Services


- [`analyticsservice`](./analyticsservice/README.md) — Analytics Service

- [`automationservice`](./automationservice/README.md) — Automation Service

- [`inventoryservice`](./inventoryservice/README.md) — Inventory Service

- [`orderservice`](./orderservice/README.md) — Order Service


## Prerequisites

- Git;
- GNU Make;
- Docker with Docker Compose v2;
- language toolchains only for host-side build, test, lint or formatting
  commands. Docker runtime builds do not require host language toolchains.

Run `make help` to list the targets generated for the languages present in this
project.

Every command below states its execution environment explicitly: `[host]`
uses the caller's language toolchain, `[Docker]` executes through containers,
and `[mixed]` orchestrates both according to the languages in this project.

## First local run

```sh
make init        # [mixed] install tooling, generate sources, and format them
make docker-up   # [Docker] build copied-source runtime images and start the stack
```

The project Makefile explicitly uses `USE_LOCAL_MODULES=1`, so a freshly
generated project builds against its sibling contract/model modules without
publishing them first. `make docker-up` builds production-style runtime images
from copied sources, generates Grafana dashboards and starts the complete
project infrastructure and all services.

```sh
make build             # [mixed] build every service without starting it
make test              # [Docker] run every language test suite
make docker-start      # [Docker] start already-built runtime images
make docker-down       # [Docker] stop the runtime stack, preserve volumes
make docker-restart    # [Docker] rebuild and restart the runtime stack
make docker-clean      # [Docker] stop the stack and remove project volumes
```

Generated `scripts/*.generated.sh` files are implementation details behind
these Make targets. Use `make help` as the public command index and invoke a
generated script directly only while diagnosing that script itself.

## Offline Docker bundle

`make docker-bundle-build` builds the service images and packages them into
one image. Set `DOCKER_BUNDLE_TAG` to choose its tag. The service Dockerfiles
generate bindings, resolve dependencies, and compile code inside Docker.
The host runs Make, Python 3 for image assembly, and Docker with Compose.
The standard dependency proxy configuration also applies to the bundle build.

Use `docker-bundle/inputs.json` to select additional project files, paths
from locally available images and build argument names. In `assets`,
identify the image by the Compose service name or an explicit image
reference. `copy` maps absolute paths in that image to paths under
`project/` in the bundle build context. Set `pull` to true for external assets that may
need to be pulled during the build. `files` adds individual project
files at their original relative paths under that same directory.
`buildArgs` passes named build variables. Keep credentials at runtime.

An optional `docker-bundle/Dockerfile` extends the `servicegen-bundle`
stage and can install a shell script at
`/usr/local/lib/servicegen-bundle/project.sh`. That script can define
`bundle_prepare`, `bundle_start_service` and `bundle_finish_startup`.
Start long-lived foreground processes with `bundle_start`.
Use `docker-bundle/project.mk` for project-specific Make configuration.
For project-specific compilation, set `prepare` in `inputs.json` to a command
that runs a Docker build and exports the artifacts. It receives the temporary
build context, the target Linux platform, and the generated service inventory
path. Export each executable and config under `services/<name>/`. The generator
uses the ordinary runtime images of unstaged services for Go, Python,
TypeScript, Rust, C++ Coro, and C++ userver. It retains each service's
filesystem, launch command, and runtime user. Bundled services share a
network namespace, so use distinct listener ports in the model. Additional
infrastructure can be included through the project extension.
Project-specific launchers can override `bundle_start_service`.
`DOCKER_BUNDLE_BUILD_TARGETS` selects prerequisites; it defaults to
`docker-build`.

These project files can be edited directly and are preserved by regeneration.

Publish ports and mount a persistent volume according to the project's bundle
configuration. The generated entrypoint runs as an ordinary Docker container.

## Build modes

Runtime, development and debugger modes are intentionally separate:

```sh
make docker-build      # [Docker] build autonomous runtime images from copied sources
make docker-up         # [Docker] build and start the complete runtime stack
make docker-start      # [Docker] start the complete stack without rebuilding images
make docker-up-dev     # [Docker] build/start services with read-only source mounts
make docker-down-dev   # [Docker] stop the development stack

make debug-analyticsservice ANALYTICS_SERVICE_DEBUG_PORT=2345 # [Docker] debug only Analytics Service

make debug-automationservice AUTOMATION_SERVICE_DEBUG_PORT=2346 # [Docker] debug only Automation Service

make debug-inventoryservice INVENTORY_SERVICE_DEBUG_PORT=2347 # [Docker] debug only Inventory Service

make debug-orderservice ORDER_SERVICE_DEBUG_PORT=2348 # [Docker] debug only Order Service

```

A debug target changes only the selected service. Other services and shared
infrastructure keep their ordinary project configuration. Override the shown
host-port variable directly in the Make invocation to run several debuggers at
once; the debugger keeps listening on port `2345` inside each container.

Application listener ports and Docker host forwarding are independent:

| Service | Container HTTP | Host HTTP default | Container gRPC | Host gRPC default |
|---|---:|---:|---:|---:|
| Analytics Service | 9093 | 9093 | 9203 | 9203 |
| Automation Service | 9094 | 9094 | 9204 | 9204 |
| Inventory Service | 9092 | 9092 | 9202 | 9202 |
| Order Service | 9091 | 9091 | 9201 | 9201 |


`<SERVICE>_HTTP_PORT` and `<SERVICE>_GRPC_PORT` override the application
listeners and the container side of each mapping. `<SERVICE>_HOST_HTTP_PORT`
and `<SERVICE>_HOST_GRPC_PORT` override only the host side. For example,
`ORDER_SERVICE_HTTP_PORT=8080 ORDER_SERVICE_HOST_HTTP_PORT=18080 make
docker-up` makes the service listen on `8080` in its container and publishes it
as `localhost:18080`. Generated Dockerfiles deliberately do not use static
`EXPOSE` metadata for configurable ports.

## Local modules and published modules

There is no filesystem auto-detection and no fallback between modes:

- project commands default to `USE_LOCAL_MODULES=1`;
- a command run inside an independent service defaults to
  `USE_LOCAL_MODULES=0`;
- `USE_LOCAL_MODULES=1` requires every referenced unpublished module in the
  generated sibling layout;
- `USE_LOCAL_MODULES=0` resolves every module at the repository and revision
  pinned by the generated service.

To verify this workspace against published modules:

```sh
make build USE_LOCAL_MODULES=0
make test USE_LOCAL_MODULES=0
make docker-up USE_LOCAL_MODULES=0
```

To move a project from local to repository modules, publish the modules at the
version declared by the DSL, regenerate the project so every service pins that
version, then use `USE_LOCAL_MODULES=0`. Do not edit generated dependency files
by hand.

For a separately obtained service and separately obtained unpublished modules,
place them under one parent directory using their generated directory names:

```text
checkout/
  service-name/
  api-module/
  model_<language>/
  another-api-module/
```

Then run the service's Make command explicitly in local mode, for example:

```sh
make -C service-name build USE_LOCAL_MODULES=1
make -C service-name docker-build USE_LOCAL_MODULES=1
```

## Quality and generated code

### Calling service-local SubStreams

If the model declares a SubStream, its owning service exposes a typed accessor:
`Lookup()` in Go, `getLookupSubStream()` in TypeScript and C++, or
`get_lookup_substream()` in Python and Rust (for an entry named Lookup).
Inject the handle through a custom maker instead of editing generated graph
assembly. Capture handles during construction and invoke them after graph binding.

Declare who calls the entry: `calls` on the stream or endpoint that owns the
calling function. The graph document then shows the call, validation finds a call
cycle, and a newly generated function has a typed dependency field named after
the entry. The declaration does not make the call and does not wire the field.

Register the call in the maker that injects the handle, on the environment this
maker received: `env.RegisterSubStreamCall(s.Lookup())` in Go,
`registerSubStreamCall` in TypeScript and C++, `register_substream_call` in
Python and Rust. The caller is the stream the maker serves. The status graph of
the running service then shows the call. Startup fails when a call is registered
twice, when its SubStream is not in the graph, or when registered calls form a
cycle. The model's `calls` and the registrations are not compared.

The entry's `valueType` is the argument type; its `source` is the result producer,
not another invocation. The graph is shared and concurrent calls keep separate
collector state. The collector returns true when it has enough results; false
continues collecting. Python uses an async value-only callback with ContextVars;
the other runtimes pass context explicitly. No endpoint or extra message ID is
required. Keep the service alive while using its handles.

Preserve runtime context in business emissions. Use cancellation/deadlines for
uncertain completion. Completion discards late results but does not forcibly stop
running branches. Business failures remain explicit result values or error paths.
Existing Join keys and pools are unchanged; avoid waiting while occupying all
workers required by the substream. Temporal is available only in Go, Python and
TypeScript, using deterministic workflow code and workflow-aware scheduling.

### Commands

```sh
make gen             # [mixed] regenerate transport and schema-owned sources
make build           # [mixed] build every service
make test            # [Docker] run every service test suite
make lint            # [Docker] run all configured linters/type checks
make architecture-check # [Docker] check graph, business code and spec tasks
make task FILE=path/to/file # [Docker] show the task of a file, its review and open questions
make next-task       # [Docker] show the next task to implement or complete
make lint-fix        # [Docker] apply supported automatic fixes
make fmt             # [mixed] format generated-language sources
make ci              # [mixed] tools + build + test + lint
make integration-test # [Docker] run the integration stack and assertions
make clean           # [host] remove language build artifacts
```

## Architecture and business task verification

Run `make architecture-check` from the project root. The analyzer uses the
existing development Compose stack with an on-demand tool container. Its rule
catalog is in `scripts/architecture-rules.generated.json` and its model-derived
task inventory is in `spec/tasks.generated.json`.

```sh
make architecture-check
make architecture-check ARCHITECTURE_CHECK_ARGS='--format json'
make architecture-check ARCHITECTURE_CHECK_ARGS='--base HEAD'
# Set TASK_PATH to the selected task path from spec/tasks.generated.json.
make architecture-check ARCHITECTURE_CHECK_ARGS="--verify-task $TASK_PATH"
```

Use the actual task path from the inventory for verification. The command runs
the task's declared project Make targets and records successful execution in
`spec/verification.json`. Evidence is bound to the project inputs. Complete the
manual checklist and behaviour assertions before recording completion.

Every rule reports an explicit status. `review_required` and `unverified`
require further review. The analyzer checks generated graph integrity, task
receipts and known source patterns. Indirect calls, external effects and business
correctness require additional review or tests. Generated language sources changed
by formatters receive a review diagnostic; changes to protected model artifacts
fail integrity verification. Use `--require-complete` for a completion audit.
Use `make architecture-check ARCHITECTURE_CHECK_ARGS="--all --review-queue"`
for the complete review queue, including unchanged functions and their tests.
Selecting an individual task also includes its review obligations, even if its
implementation has not changed. Recorded findings must be resolved, not merely
answered, before verification can complete a task.

## Regeneration and merge

The generator can update an existing project without overwriting business
code. Run merge commands from the project root:

```sh
make merge-check ARCHIVE=/absolute/path/project.zip # preview; do not change files
make merge ARCHIVE=/absolute/path/project.zip       # apply the generated archive
make merge-validate                                 # validate generated/business boundaries
```

`merge-check` is the safe command to use in CI or before accepting a generator
upgrade. The merge formats new and updated sources in Docker with the settings
of this project; preserved application files are not touched. Formatter images
are built once per language and then reused. Set `SERVICEGEN_MERGE_FORMAT=0` to
merge without formatting. Project-specific merge hooks and exclusions are documented next to
the generated merge scripts; do not edit generated files merely to preserve a
custom change.

## Publishing independent repositories

Each service and module is independently publishable; the project repository
is only their workspace and orchestration layer.

```sh
make git-push       # generate and push configured modules, services, and project
make git-init       # git-push, then synchronize language dependency manifests
make go-mod-sync    # Go only: synchronize manifests after publishing tags
```

Individual `git-push-<component>` targets are listed by `make help`. Destructive
`git-delete*` targets delete configured remote repositories and are never part
of build or regeneration. Review the resolved repository names before invoking
them.


### Go

```sh
make golang-build     # [host]
make golang-test      # [Docker]
make golang-lint      # [Docker]
make golang-lint-fix  # [Docker]
make golang-codegen   # [host]
make go-mod-sync      # [host]
make golang-race-build # [Docker] build every Go service with the race detector
make golang-race-up    # [Docker] build and start the complete race-enabled stack
make golang-race-start # [Docker] start already-built race images
make golang-race-down  # [Docker] validate race logs/exits and stop the stack
```



### C++ / userver

```sh
make cpp-build         # [Docker] Debug build
make cpp-test          # [Docker] Debug build and tests
make cpp-release-build # [Docker] optimized build
make cpp-release-test  # [Docker] optimized build and tests
make cpp-asan-test     # [Docker] AddressSanitizer + UndefinedBehaviorSanitizer
make cpp-tsan-test     # [Docker] ThreadSanitizer
make cpp-lint          # [Docker]
make cpp-format        # [Docker]
make cpp-package       # [host] package standalone service directories
```

Sanitizer builds use `RelWithDebInfo` (`-O2`, debug symbols, no stripping) for
service/host libraries and the regular `Release` profile for Conan build tools.






## Optional dependency proxy

Proxy use is selected only by the caller environment and does not change local
module selection. Without `DEPENDENCY_PROXY_DIR`, builds use normal upstream
registries. With it, package, archive and Git downloads use the persistent
Nexus/Git-mirror stack and never bypass it.

```sh
export DEPENDENCY_PROXY_DIR=/absolute/path/to/dependency-proxy-data
make DEPENDENCY_PROXY_ACCEPT_EULA=true dependency-cache-up # [Docker] first start only
make dependency-cache-status       # [Docker]
make dependency-cache-refresh      # [Docker] refresh every mirrored Git repository
eval "$(make -s dependency-cache-env)" # [host] print/apply package-manager routing
make dependency-cache-docker-build # [Docker] prefetch/cache base images
make dependency-cache-down         # [Docker] preserve cached data
make dependency-cache-clean        # [Docker] delete all proxy and mirror data
```

Set `DEPENDENCY_PROXY_DIR` before every command that must use the proxy. Set it
to an empty value to use upstream registries directly; when it is absent and
`~/.servicegen/dependency-proxy` holds a prepared cache, `make` prints a warning. After publishing a new internal tag,
run `make dependency-cache-refresh` before a build that consumes that tag; a
failed refresh stops instead of silently serving an older revision. In either
mode download failures are retried but never routed through a hidden fallback.

See [`dependency-cache/README.generated.md`](./dependency-cache/README.generated.md)
for setup, routing, retry, Linux/macOS Docker-host details and cache
maintenance.

## Kubernetes

```sh
make kubernetes-up      # [Docker] build, deploy and verify the local cluster
make kubernetes-build   # [Docker] build and publish images to its local registry
make kubernetes-services-up # [Docker] replace services in the running cluster
make kubernetes-deploy  # [Docker] install infrastructure and service Helm releases
make kubernetes-test    # [Docker] verify rollouts and metrics
make kubernetes-status  # [Docker]
make kubernetes-down    # [Docker] preserve cluster volumes
make kubernetes-clean   # [Docker] remove the cluster and its volumes
```

The shorter `k8s-*` aliases provide the same operations. Kubernetes-specific
details are in
[`kubernetes/README.generated.md`](./kubernetes/README.generated.md).