#!/usr/bin/env bash
set -euo pipefail
project=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
cd "$project"
compose=(docker compose -f docker-compose.yml)
# The generated makefile exports the language-specific runtime overlays.
for file in ${DOCKER_COMPOSE_RUNTIME_FILES:-}; do
    compose+=(-f "$file")
done
compose+=(-f docker-compose.dev.generated.yml)
# The tag identifies the checker's own files. An existing image is reused: even a
# fully cached build asks the registry about the base image every time.
ARCHITECTURE_CHECK_IMAGE_TAG=$(cat scripts/architecture-check.generated.Dockerfile \
    scripts/architecture-requirements.generated.txt scripts/architecture_check.generated.py \
    scripts/architecture_syntax_generated.py scripts/architecture_review.py \
    scripts/architecture-rules.generated.json |
    { sha256sum 2>/dev/null || shasum -a 256; } | cut -c1-16)
export ARCHITECTURE_CHECK_IMAGE_TAG
if ! docker image inspect "servicegen-architecture-check:$ARCHITECTURE_CHECK_IMAGE_TAG" >/dev/null 2>&1; then
    "${compose[@]}" build architecture-check >&2
fi
run=("${compose[@]}" run --rm --no-deps -T --user "$(id -u):$(id -g)")
verify=0
for argument in "$@"; do
    if [[ "$argument" == --verify-task ]]; then verify=1; fi
    if [[ "$argument" == --review-answer || "$argument" == --review-queue || "$argument" == --review-summary || "$argument" == --review-next ]]; then
        exec "${run[@]}" -v "$project/spec:/project/spec" architecture-check "$@"
    fi
done
if [[ "$verify" -eq 0 ]]; then
    exec "${run[@]}" architecture-check "$@"
fi
# Run the verification commands through the project's existing Make targets.
# The analysis container receives project files read-only, except spec during
# final recording. It has neither a Docker socket nor application toolchains.
if ! plan=$("${run[@]}" architecture-check "$@" --verification-plan); then
    printf '%s\n' "$plan"
    exit 1
fi
revision=""
while IFS= read -r line; do
    case "$line" in
        fingerprint:*) revision=${line#fingerprint:} ;;
        target:test|target:build|target:python-lint|target:integration-test)
            make "${line#target:}" >&2 ;;
        *) echo "Invalid architecture verification plan" >&2; exit 1 ;;
    esac
done <<< "$plan"
if [[ ! "$revision" =~ ^[0-9a-f]{64}$ ]]; then
    echo "Missing architecture verification fingerprint" >&2; exit 1
fi
exec "${run[@]}" -v "$project/spec:/project/spec" architecture-check "$@" --record-verification "$revision"
