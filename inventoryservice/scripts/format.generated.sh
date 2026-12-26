#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/dependency-proxy-env.generated.sh"

# Formatting deliberately edits source; ordinary build/lint mounts remain read-only.
exec docker compose -f docker-compose.cmake.generated.yml run --build --rm \
  --volume "$PWD:/workspace/source:rw" cpp-build \
  /bin/bash -lc '
    mapfile -d "" sources < <(
      find . -type d \
        \( -name build -o -name "cmake-build*" -o -name CMakeFiles -o -name _deps \
           -o -name .dependencies -o -name .artifacts -o -name .private -o -name .git \
           -o -name .cache -o -name .venv -o -name node_modules -o -name target -o -name dist \) \
        -prune -o -type f \
        \( -name "*.cpp" -o -name "*.hpp" -o -name "*.h" \) -print0
    )
    if ((${#sources[@]})); then
      clang-format -i "${sources[@]}"
    fi
  '