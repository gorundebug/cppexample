#!/usr/bin/env bash
# Starts the example with its real broker and Temporal, runs the integration
# test inside its network and removes everything the test started.
set -euo pipefail
cd "$(dirname "$0")/../.."

export COMPOSE_PROJECT_NAME="$(basename "$PWD")-integration-test"
files="${DOCKER_COMPOSE_RUNTIME_FILES:-} tests/integration/docker-compose.yml"
run_make() { "${MAKE:-make}" --no-print-directory "$@" DOCKER_COMPOSE_RUNTIME_FILES="$files"; }

compose=(docker compose -f docker-compose.yml)
for file in $files; do
  compose+=(-f "$file")
done

finish() {
  result=$?
  trap - EXIT
  if ((result != 0)); then
    "${compose[@]}" ps --all || true
    "${compose[@]}" logs --no-color --tail 60 \
      orderservice inventoryservice analyticsservice automationservice || true
  fi
  run_make docker-clean || result=1
  exit "$result"
}
trap finish EXIT

run_make docker-up
"${compose[@]}" run --rm integration-test
