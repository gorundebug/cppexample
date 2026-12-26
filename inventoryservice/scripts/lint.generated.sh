#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/dependency-proxy-env.generated.sh"

exec docker compose -f docker-compose.cmake.generated.yml run --build --rm cpp-build \
  /bin/bash -lc '
    set -euo pipefail
    source scripts/configure-git-auth.generated.sh
    ./scripts/conan-install.generated.sh Debug /workspace/build/conan-debug
    conan_toolchain="$(cat /workspace/build/conan-debug/toolchain.path)"
    cmake --fresh --preset docker-debug \
      -DCMAKE_TOOLCHAIN_FILE="$conan_toolchain" \
      -DMODULES_ROOT=/workspace/modules \
      -DFETCH_CPP_DEPENDENCIES="${FETCH_CPP_DEPENDENCIES:-OFF}" \
      -DCMAKE_EXPORT_COMPILE_COMMANDS=ON

    mapfile -d "" sources < <(
      find . -type d \
        \( -name build -o -name "cmake-build*" -o -name CMakeFiles -o -name _deps \
           -o -name .dependencies -o -name .artifacts -o -name .private -o -name .git \
           -o -name .cache -o -name .venv -o -name node_modules -o -name target -o -name dist \) \
        -prune -o -type f \
        \( -name "*.cpp" -o -name "*.hpp" -o -name "*.h" \) -print0
    )
    if ((${#sources[@]})); then
      clang-format --dry-run --Werror "${sources[@]}"
    fi

    mapfile -d "" translation_units < <(
      find . -type d \
        \( -name build -o -name "cmake-build*" -o -name CMakeFiles -o -name _deps \
           -o -name .dependencies -o -name .artifacts -o -name .private -o -name .git \
           -o -name .cache -o -name .venv -o -name node_modules -o -name target -o -name dist \) \
        -prune -o -type f \
        -name "*.cpp" -print0
    )
    for source in "${translation_units[@]}"; do
      clang-tidy -p /workspace/build "$source"
    done
  '