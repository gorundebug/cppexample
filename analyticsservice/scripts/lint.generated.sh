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

    # clang-tidy reads the headers that the build generates from the contracts.
    mapfile -t generated_headers < <(
      ninja -C /workspace/build -t targets all |
        sed -n "s/^\(.*\.hp\{0,2\}\): CUSTOM_COMMAND.*/\1/p"
    )
    if ((${#generated_headers[@]})); then
      ninja -C /workspace/build "${generated_headers[@]}"
    fi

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
    # The build passes the private headers of GCC explicitly; clang-tidy needs its own.
    tidy_database="$(mktemp -d)"
    sed "s#/usr/lib/gcc/[^ ]*/include #$(clang -print-resource-dir)/include #g" \
      /workspace/build/compile_commands.json >"$tidy_database/compile_commands.json"
    # Files are checked in parallel; each writes its complete output at once.
    failures="$(mktemp)"
    jobs="$(nproc)"
    tidy() {
      local output status=0
      output="$(clang-tidy -p "$tidy_database" "$1" 2>&1)" || status=$?
      printf "%s\n" "$output"
      if ((status)); then printf "%s\n" "$1" >>"$failures"; fi
    }
    running=0
    for source in "${translation_units[@]}"; do
      if ((running == jobs)); then
        wait -n || true
        running=$((running - 1))
      fi
      tidy "$source" &
      running=$((running + 1))
    done
    wait
    if [[ -s "$failures" ]]; then
      echo "clang-tidy failed for:"
      sort "$failures"
      exit 1
    fi
  '