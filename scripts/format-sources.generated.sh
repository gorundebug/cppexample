#!/usr/bin/env bash
# Runs inside a formatter image, which contains only the tools. Reads a tar archive with sources and formatter
# settings from stdin and writes the archive with formatted sources to stdout.
# A file that cannot be parsed stays as it is; its error goes to stderr.
set -euo pipefail

language="$1"
workspace="$(mktemp -d)"
cd "$workspace"
tar -xf -
export HOME="$workspace/.servicegen-format"

files=()
while IFS= read -r -d '' option && IFS= read -r -d '' file; do
    files+=("./$file")
done < .servicegen-format/files

format_go() {
    local prefix option file selected
    local -A prefixes=()
    while IFS= read -r -d '' option && IFS= read -r -d '' file; do
        prefixes["prefix:$option"]=1
    done < .servicegen-format/files
    for prefix in "${!prefixes[@]}"; do
        prefix="${prefix#prefix:}"
        selected=()
        while IFS= read -r -d '' option && IFS= read -r -d '' file; do
            if [[ "$option" == "$prefix" ]]; then selected+=("./$file"); fi
        done < .servicegen-format/files
        # -format-only groups imports without adding or removing them.
        printf '%s\0' "${selected[@]}" | xargs -0 goimports -format-only -local "$prefix" -w >&2 || true
    done
}

format_rust() {
    local option file directory
    # Reading stdin formats one file without following its module declarations:
    # some modules appear only after the transport code is generated.
    while IFS= read -r -d '' option && IFS= read -r -d '' file; do
        directory="$(dirname "./$file")"
        if (cd "$directory" && rustfmt --edition "$option" --emit stdout) \
            < "$file" > .servicegen-format/output 2> .servicegen-format/errors; then
            cat .servicegen-format/output > "$file"
        else
            printf '%s: ' "$file" >&2
            cat .servicegen-format/errors >&2
        fi
    done < .servicegen-format/files
}

case "$language" in
    go) format_go ;;
    rust) format_rust ;;
    cpp) printf '%s\0' "${files[@]}" | xargs -0 clang-format -i >&2 ;;
    python) printf '%s\0' "${files[@]}" | xargs -0 ruff format --no-cache --quiet >&2 || true ;;
    typescript) printf '%s\0' "${files[@]}" | xargs -0 prettier --write --log-level warn >&2 || true ;;
    *) echo "Unknown language: $language" >&2; exit 2 ;;
esac

printf '%s\0' "${files[@]}" | tar -cf - --null --files-from=-
