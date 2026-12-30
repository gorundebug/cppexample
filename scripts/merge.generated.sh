#!/usr/bin/env bash
# Merge a newly generated archive into an existing project.
#
# A file is replaced only when its basename contains "generated" or its exact
# project-relative path is listed in scripts/merge-overwrite.txt (or in an
# explicit list passed with --overwrite-list). The
# user-owned scripts/merge_file.sh and scripts/merge_post.sh hooks may customize
# that policy without changing this generated merge engine.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="${SERVICEGEN_PROJECT_DIR_OVERRIDE:-$(cd "$SCRIPT_DIR/.." && pwd)}"
if [[ ! -d "$PROJECT_DIR" ]]; then
    printf '%s\n' "[SG_MERGE_INVALID_ARGUMENT] project directory '$PROJECT_DIR' was not found" >&2
    exit 1
fi
PROJECT_DIR="$(cd "$PROJECT_DIR" && pwd)"
MERGE_LOG=""

log() {
    printf '%s\n' "$*"
    if [[ -n "$MERGE_LOG" ]]; then printf '%s\n' "$*" >> "$MERGE_LOG"; fi
}

log_error() {
    printf '%s\n' "$*" >&2
    if [[ -n "$MERGE_LOG" ]]; then printf '%s\n' "$*" >> "$MERGE_LOG"; fi
}

DRY_RUN=0
REMOVE_STALE=0
ARCHIVE=""
EXPLICIT_OVERWRITE_LIST=""
REPORT_JSON=""
while [[ $# -gt 0 ]]; do
    case "$1" in
        --dry-run)
            DRY_RUN=1
            shift
            ;;
        --remove-stale)
            REMOVE_STALE=1
            shift
            ;;
        --overwrite-list)
            if [[ $# -lt 2 || -z "$2" ]]; then
                log_error "[SG_MERGE_INVALID_ARGUMENT] --overwrite-list requires a file"
                exit 2
            fi
            EXPLICIT_OVERWRITE_LIST="$2"
            shift 2
            ;;
        --report-json)
            if [[ $# -lt 2 || -z "$2" ]]; then
                log_error "[SG_MERGE_INVALID_ARGUMENT] --report-json requires a file"
                exit 2
            fi
            REPORT_JSON="$2"
            shift 2
            ;;
        -*)
            log_error "[SG_MERGE_INVALID_ARGUMENT] unsupported option '$1'"
            exit 2
            ;;
        *)
            if [[ -n "$ARCHIVE" ]]; then
                log_error "[SG_MERGE_INVALID_ARGUMENT] only one archive may be specified"
                exit 2
            fi
            ARCHIVE="$1"
            shift
            ;;
    esac
done

if [[ -z "$ARCHIVE" ]]; then
    log_error "[SG_MERGE_INVALID_ARGUMENT] Usage: $0 [--dry-run] [--remove-stale] [--overwrite-list <file>] [--report-json <file>] <archive.zip|archive.tar.gz>"
    exit 2
fi
if [[ ! -f "$ARCHIVE" ]]; then
    log_error "[SG_MERGE_INVALID_ARGUMENT] archive '$ARCHIVE' was not found"
    exit 1
fi
if [[ -n "$EXPLICIT_OVERWRITE_LIST" && ! -f "$EXPLICIT_OVERWRITE_LIST" ]]; then
    log_error "[SG_MERGE_INVALID_ARGUMENT] overwrite list '$EXPLICIT_OVERWRITE_LIST' was not found"
    exit 1
fi

OVERWRITE_LIST="$SCRIPT_DIR/merge-overwrite.txt"
MERGE_FILE_HOOK="$SCRIPT_DIR/merge_file.sh"
MERGE_POST_HOOK="$SCRIPT_DIR/merge_post.sh"
TMP_DIR="$(mktemp -d "${TMPDIR:-/tmp}/servicegen-merge.XXXXXX")"
trap 'rm -rf "$TMP_DIR"' EXIT
REPORT_EVENTS="$TMP_DIR/report-events.bin"
: > "$REPORT_EVENTS"
if [[ "$DRY_RUN" -eq 1 ]]; then
    MERGE_LOG="$TMP_DIR/merge.log"
else
    LOCAL_STATE_DIR="$PROJECT_DIR/.servicegen"
    MERGE_LOG="$LOCAL_STATE_DIR/merge.log"
    mkdir -p "$LOCAL_STATE_DIR"
fi
: > "$MERGE_LOG"
log "Servicegen merge started at $(date -u '+%Y-%m-%dT%H:%M:%SZ')"
log "Log: $MERGE_LOG"

log "Unpacking '$ARCHIVE' ..."
case "$ARCHIVE" in
    *.zip) unzip -q "$ARCHIVE" -d "$TMP_DIR" ;;
    *.tar.gz|*.tgz) tar -xzf "$ARCHIVE" -C "$TMP_DIR" ;;
    *)
        log_error "[SG_MERGE_UNSUPPORTED_ARCHIVE] unsupported archive format (supported: .zip, .tar.gz)"
        exit 1
        ;;
esac

SRC_ROOT=""
for candidate in "$TMP_DIR"/*/; do
    if [[ -d "$candidate" ]]; then
        SRC_ROOT="${candidate%/}"
        break
    fi
done
if [[ -z "$SRC_ROOT" ]]; then
    SRC_ROOT="$TMP_DIR"
fi
# Reconcile generated task documents by stable function identity before any
# destination files are changed. This runs on the temporary incoming archive.
PREPARED_TASKS="$TMP_DIR/prepared-spec-tasks.txt"
: > "$PREPARED_TASKS"
if [[ -f "$SRC_ROOT/scripts/architecture_check.generated.py" && -f "$SRC_ROOT/spec/tasks.generated.json" ]]; then
    python3 -B "$SRC_ROOT/scripts/architecture_check.generated.py" --project "$PROJECT_DIR" --prepare-spec-merge "$SRC_ROOT" > "$PREPARED_TASKS"
fi

validate_relative_path() {
    local path="$1"
    if [[ -z "$path" || "$path" == /* || "$path" == "." ||
          "$path" == ".." || "$path" == ../* || "$path" == */../* ||
          "$path" == */.. ]]; then
        return 1
    fi
}

# The incoming list is authoritative for this merge, so both additions and
# removals take effect immediately. Fall back to the installed list only for
# legacy archives that do not carry one.
INCOMING_OVERWRITE_LIST="$SRC_ROOT/scripts/merge-overwrite.txt"
OVERWRITE_PATHS=()
ACTIVE_OVERWRITE_LIST="$OVERWRITE_LIST"
if [[ -n "$EXPLICIT_OVERWRITE_LIST" ]]; then
    ACTIVE_OVERWRITE_LIST="$EXPLICIT_OVERWRITE_LIST"
elif [[ -f "$INCOMING_OVERWRITE_LIST" ]]; then
    ACTIVE_OVERWRITE_LIST="$INCOMING_OVERWRITE_LIST"
fi
log "Overwrite list: $ACTIVE_OVERWRITE_LIST"
for active_list in "$ACTIVE_OVERWRITE_LIST"; do
    [[ -f "$active_list" ]] || continue
    while IFS= read -r path || [[ -n "$path" ]]; do
        path="${path#"${path%%[![:space:]]*}"}"
        path="${path%"${path##*[![:space:]]}"}"
        [[ -z "$path" || "$path" == \#* ]] && continue
        path="${path#./}"
        if ! validate_relative_path "$path"; then
            log_error "[SG_MERGE_INVALID_PATH] invalid path in $active_list: '$path'"
            exit 1
        fi
        OVERWRITE_PATHS+=("$path")
    done < "$active_list"
done

OVERWRITE_PATHS_FILE="$TMP_DIR/overwrite-paths.txt"
printf '%s\n' "${OVERWRITE_PATHS[@]:-}" > "$OVERWRITE_PATHS_FILE"

# Explicit pack ownership takes precedence over the legacy basename heuristic.
# Keep the installed manifest: after the merge it is still needed to find stale
# generated files that no longer occur in the incoming pack selection.
TEMPLATE_OWNERSHIP_PATH="scripts/template-ownership.generated.tsv"
INSTALLED_OWNERSHIP="$TMP_DIR/installed-ownership.tsv"
if [[ -f "$PROJECT_DIR/$TEMPLATE_OWNERSHIP_PATH" ]]; then
    cp "$PROJECT_DIR/$TEMPLATE_OWNERSHIP_PATH" "$INSTALLED_OWNERSHIP"
fi

# Decisions about thousands of files are made in one process. Starting programs
# or scanning the ownership list for each file takes minutes in a large project.
merge_plan() {
    python3 -I -B - "$SRC_ROOT" "$PROJECT_DIR" "$TMP_DIR" \
        "$SRC_ROOT/$TEMPLATE_OWNERSHIP_PATH" "$INSTALLED_OWNERSHIP" "$@" <<'PY'
import errno
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

incoming, project, temporary = map(Path, sys.argv[1:4])
incoming_ownership, installed_ownership = map(Path, sys.argv[4:6])
command, *arguments = sys.argv[6:]
sys.stdout.reconfigure(encoding="utf-8", errors="surrogateescape")
sys.stderr.reconfigure(encoding="utf-8", errors="surrogateescape")
IGNORED = {
    ".git", ".servicegen", ".dependencies", ".artifacts", ".cache", ".venv",
    ".local-dependencies", "__pycache__", "build", "dist", "dist-test",
    "node_modules", "target", "tmp", "tools",
}


class MergeError(Exception):
    def __init__(self, message, status=1):
        super().__init__(message)
        self.status = status


def lines(path):
    if not path.is_file():
        return []
    text = path.read_bytes().decode("utf-8", errors="surrogateescape")
    return [line for line in text.split("\n") if line]


def write_lines(path, values):
    text = "".join(value + "\n" for value in values)
    path.write_bytes(text.encode("utf-8", errors="surrogateescape"))


def valid(relative):
    return not (relative in ("", ".", "..") or relative.startswith(("/", "../"))
                or "/../" in relative or relative.endswith("/.."))


def ownership(path, root=None):
    policies = {}
    if not path.is_file():
        return policies
    entries = path.read_bytes().decode("utf-8", errors="surrogateescape").split("\n")
    if entries[0] != "# servicegen template ownership v1alpha1":
        raise MergeError(f"[SG_MERGE_INVALID_PATH] unsupported template ownership manifest '{path}'")
    for entry in entries:
        if not entry.strip("\t") or entry.startswith("#"):
            continue
        policy, _, relative = entry.partition("\t")
        if policy not in ("generated", "create-only") or not valid(relative) or any(c in relative for c in "\t\r\\"):
            raise MergeError(f"[SG_MERGE_INVALID_PATH] invalid template ownership entry in '{path}'")
        if root and not (root / relative).is_file():
            raise MergeError(f"[SG_MERGE_INVALID_PATH] template ownership references missing '{relative}'")
        policies.setdefault(relative, policy)
    return policies


def files(root, ignored=()):
    found = []
    for directory, directories, names in os.walk(root):
        directories[:] = [name for name in directories if name not in ignored]
        for name in names:
            path = os.path.join(directory, name)
            if name not in ignored and os.path.isfile(path) and not os.path.islink(path):
                found.append(os.path.relpath(path, root))
    return sorted(found, key=os.fsencode)


def is_generated(relative):
    return "generated" in relative.rsplit("/", 1)[-1]


def defaults(actions_path, flags_path, overwrite_path, prepared_path):
    """Select the default action of every incoming file."""
    policies = ownership(incoming_ownership, incoming)
    ownership(installed_ownership)
    overwrite, prepared = set(lines(Path(overwrite_path))), set(lines(Path(prepared_path)))
    actions, flags = [], []
    for relative in files(incoming):
        if not valid(relative):
            raise MergeError(f"[SG_MERGE_INVALID_PATH] invalid archive path '{relative}'")
        policy = policies.get(relative)
        if not (project / relative).is_file():
            action = "ADD"
        elif relative in prepared:
            action = "UPD"
        elif policy == "create-only":
            action = "SKP"
        elif policy == "generated" or is_generated(relative):
            action = "UPD"
        elif relative in overwrite:
            action = "OVR"
        else:
            action = "SKP"
        actions.append(f"{action}\t{relative}")
        flags.append(f"{action}\t{int(is_generated(relative))}\t{int(relative in overwrite)}\t{relative}")
    write_lines(Path(actions_path), actions)
    write_lines(Path(flags_path), flags)


def run_hook(hook, arguments, environment):
    options = dict(env=environment, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    try:
        return subprocess.run([hook, *arguments], check=False, **options)
    except OSError as error:
        if error.errno != errno.ENOEXEC:
            raise MergeError(f"[SG_MERGE_HOOK_FAILED] cannot run '{hook}': {error}") from error
        return subprocess.run(["bash", hook, *arguments], check=False, **options)


def resolve(flags_path, decisions_path, hook, dry_run, jobs):
    """Run the file hook for every incoming file and record the final actions."""
    entries = [line.split("\t", 3) for line in lines(Path(flags_path))]
    if not jobs.isdigit() or int(jobs) < 1:
        raise MergeError("[SG_MERGE_INVALID_ARGUMENT] SERVICEGEN_MERGE_JOBS must be a positive number", 2)
    roots = [temporary / name for name in ("decisions", "hook-output", "hook-approvals")]
    for parent in {"", *(os.path.dirname(relative) for *_, relative in entries)}:
        for root in roots:
            (root / parent).mkdir(parents=True, exist_ok=True)
    decisions, outputs, approvals = roots
    environment = dict(os.environ, SERVICEGEN_MERGE_DRY_RUN=dry_run,
                       SERVICEGEN_PROJECT_DIR=str(project), SERVICEGEN_INCOMING_ROOT=str(incoming))

    def call(entry):
        action, generated, overwrite, relative = entry
        current = project / relative
        return run_hook(hook, [relative, str(current) if current.is_file() else "", str(incoming / relative),
                               str(outputs / relative), action, generated, overwrite], environment)

    overrides, resolved = 0, []
    executor = ThreadPoolExecutor(max_workers=int(jobs))
    calls = [executor.submit(call, entry) for entry in entries] if hook else []
    try:
        for index, (default, _, _, relative) in enumerate(entries):
            action, status, present = default, 0, (project / relative).is_file()
            if hook:
                result = calls[index].result()
                status = result.returncode
                message = result.stdout.decode("utf-8", errors="surrogateescape")
                for line in message.removesuffix("\n").split("\n") if message else []:
                    print(f"    hook[{relative}]: {line}")
            if status == 10:
                action = "SKP"
            elif status == 11:
                action = "OVR" if present else "ADD"
            elif status == 12:
                if not (outputs / relative).is_file():
                    raise MergeError(f"[SG_MERGE_HOOK_OUTPUT_MISSING] hook for '{relative}' returned 12 but did not write '{outputs / relative}'")
                action = "MRG" if present else "ADD_HOOK"
            elif status:
                status = status if status > 0 else 128 - status
                raise MergeError(f"[SG_MERGE_HOOK_FAILED] hook for '{relative}' failed with exit code {status}", status)
            overrides += action != default or action in ("MRG", "ADD_HOOK")
            if status in (10, 12):
                write_lines(approvals / relative, [str(status)])
            write_lines(decisions / relative, [action])
            resolved.append(f"{action}\t{relative}")
    finally:
        # After a failure the remaining hooks are not started.
        for pending in calls:
            pending.cancel()
        executor.shutdown(wait=True)
    write_lines(Path(decisions_path), resolved)
    write_lines(temporary / "hook-overrides", [str(overrides)])


def unchanged(source, target):
    return (target.is_file() and source.stat().st_mode & 0o777 == target.stat().st_mode & 0o777
            and source.stat().st_size == target.stat().st_size and source.read_bytes() == target.read_bytes())


def install(decisions_path, events_path, changed_path, merge_script, dry_run):
    """Install the selected files. A file with the same content and mode is not
    written, so its time does not cause a rebuild of everything that uses it."""
    counts = dict.fromkeys(("ADDED", "UPDATED", "OVERWRITTEN", "PRESERVED", "UNCHANGED"), 0)
    counters = {"ADD": "ADDED", "ADD_HOOK": "ADDED", "UPD": "UPDATED", "OVR": "OVERWRITTEN", "MRG": "OVERWRITTEN"}
    changed, events = [], []
    for line in lines(Path(decisions_path)):
        action, relative = line.split("\t", 1)
        target = project / relative
        events += [action, relative]
        if action == "SKP":
            present = target.is_file()
            counts["PRESERVED"] += present
            print(f"  SKP  {relative}" + ("" if present else " [hook]"))
            continue
        hook = action in ("MRG", "ADD_HOOK")
        source = (temporary / "hook-output" if hook else incoming) / relative
        same = unchanged(source, target)
        print(f"  {action[:3]}  {relative}" + (" [hook]" if hook else "") + (" [unchanged]" if same else ""))
        counts[counters[action]] += 1
        counts["UNCHANGED"] += same
        if same:
            continue
        changed.append(relative)
        if dry_run == "1":
            continue
        if str(target) == merge_script:
            # Bash is still reading this script; it is replaced at the end.
            target = target.with_name(".merge-script.new")
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            shutil.copymode(source, target)
        except OSError as error:
            raise MergeError(f"[SG_MERGE_INSTALL_FAILED] cannot install '{relative}': {error}") from error
    write_lines(Path(changed_path), changed)
    Path(events_path).write_bytes("".join(f"{item}\0" for item in events).encode("utf-8", errors="surrogateescape"))
    write_lines(temporary / "install-counts", [" ".join(str(value) for value in counts.values())])


def stale(result_path, overwrite_path, explicit):
    """List managed project files that are absent from the archive."""
    policies = {**ownership(installed_ownership), **ownership(incoming_ownership)}
    overwrite = set(lines(Path(overwrite_path))) if explicit == "1" else set()
    write_lines(Path(result_path), [
        relative for relative in files(project, IGNORED)
        if policies.get(relative) != "create-only"
        and (policies.get(relative) == "generated" or is_generated(relative) or relative in overwrite)
        and not (incoming / relative).is_file()
    ])


try:
    {"defaults": defaults, "resolve": resolve, "install": install, "stale": stale}[command](*arguments)
except MergeError as error:
    sys.stdout.flush()
    print(error, file=sys.stderr)
    raise SystemExit(error.status)
PY
}

# Run one planning step; its output and errors go to the merge log.
run_merge_plan() {
    local status=0 line
    merge_plan "$@" > "$TMP_DIR/plan.out" 2> "$TMP_DIR/plan.err" || status=$?
    while IFS= read -r line || [[ -n "$line" ]]; do log "$line"; done < "$TMP_DIR/plan.out"
    while IFS= read -r line || [[ -n "$line" ]]; do log_error "$line"; done < "$TMP_DIR/plan.err"
    if [[ "$status" -ne 0 ]]; then exit "$status"; fi
}

# These files are produced by language tools after the servicegen archive is
# merged. Their own clean-generation commands own stale-file removal.
is_external_generated_output() {
    local path="$1"
    [[ "$path" == */src/generated/grpc/proto/* ||
       "$path" == */src/generated/http/index.generated.ts ||
       "$path" == */src/generated/http/zod.generated.ts ]]
}

ADDED=0
UPDATED=0
OVERWRITTEN=0
PRESERVED=0
UNCHANGED=0
STALE=0
REMOVED=0
HOOK_OVERRIDES=0
POST_HOOKS=0
SELF_UPDATE=""

if [[ "$DRY_RUN" -eq 1 ]]; then
    log "Merge preview (no files will be changed):"
else
    log "Merging generated project:"
fi

# Verify the original generator archive before the trusted formatter changes
# its managed source digests. No project hook has run yet.
INTEGRITY_CHECKER="$SRC_ROOT/scripts/architecture_check.generated.py"
INTEGRITY_SNAPSHOT="$TMP_DIR/integrity-snapshot.json"
INTEGRITY_PLAN="$TMP_DIR/integrity-plan.json"
if [[ -f "$SRC_ROOT/scripts/architecture-integrity.generated.json" && -f "$INTEGRITY_CHECKER" ]] && \
   grep -Fq 'def snapshot_merge_integrity(' "$INTEGRITY_CHECKER"; then
    python3 -B "$INTEGRITY_CHECKER" --project "$PROJECT_DIR" \
        --snapshot-merge-integrity "$SRC_ROOT" > "$INTEGRITY_SNAPSHOT"
fi
# Select the default action of every incoming file.
DEFAULT_ACTIONS="$TMP_DIR/default-actions.tsv"
run_merge_plan defaults "$DEFAULT_ACTIONS" "$TMP_DIR/default-flags.tsv" "$OVERWRITE_PATHS_FILE" "$PREPARED_TASKS"

# Format incoming sources in Docker before any project file is changed. Files
# that the merge preserves are not formatted.
FORMATTER="$SRC_ROOT/scripts/format_sources.generated.py"
if [[ "${SERVICEGEN_MERGE_FORMAT:-1}" == 0 ]]; then
    log "Formatting: disabled by SERVICEGEN_MERGE_FORMAT=0"
elif [[ -f "$FORMATTER" ]]; then
    log "Formatting incoming sources:"
    FORMATTER_OUTPUT="$TMP_DIR/formatter.log"
    FORMATTER_STATUS=0
    python3 -B "$FORMATTER" --incoming "$SRC_ROOT" --project "$PROJECT_DIR" \
        --actions "$DEFAULT_ACTIONS" > "$FORMATTER_OUTPUT" 2>&1 || FORMATTER_STATUS=$?
    while IFS= read -r line || [[ -n "$line" ]]; do
        if [[ "$FORMATTER_STATUS" -eq 0 ]]; then log "$line"; else log_error "$line"; fi
    done < "$FORMATTER_OUTPUT"
    if [[ "$FORMATTER_STATUS" -ne 0 ]]; then
        log_error "The project was not changed. Start Docker and repeat the merge, or set SERVICEGEN_MERGE_FORMAT=0 to merge unformatted sources."
        exit 1
    fi
fi

# The released formatter updates the incoming manifest to the formatted
# generated bytes. Verify that exact baseline before resolving project hooks;
# never derive it from installed project files.
if [[ -f "$INTEGRITY_SNAPSHOT" ]]; then
    python3 -B "$INTEGRITY_CHECKER" --project "$PROJECT_DIR" \
        --snapshot-merge-integrity "$SRC_ROOT" > "$INTEGRITY_SNAPSHOT"
fi

# Resolve every per-file hook before changing the project. A failing hook thus
# cannot leave a partially applied merge behind. Hooks of different files run in
# parallel; SERVICEGEN_MERGE_JOBS=1 runs them one by one in path order.
log "Resolving file hooks:"
HOOK_APPROVALS="$TMP_DIR/hook-approvals"
DECISIONS="$TMP_DIR/decisions.tsv"
ACTIVE_FILE_HOOK=""
if [[ -x "$MERGE_FILE_HOOK" ]]; then ACTIVE_FILE_HOOK="$MERGE_FILE_HOOK"; fi
run_merge_plan resolve "$TMP_DIR/default-flags.tsv" "$DECISIONS" "$ACTIVE_FILE_HOOK" "$DRY_RUN" "${SERVICEGEN_MERGE_JOBS:-8}"
read -r HOOK_OVERRIDES < "$TMP_DIR/hook-overrides"

# Capture the pristine generated digests and the exact selected hook output
# before installation. The installed architecture checker must not adopt a
# hash merely because a file happens to be present in the working tree.
if [[ -f "$INTEGRITY_SNAPSHOT" ]]; then
    python3 -B "$INTEGRITY_CHECKER" --project "$PROJECT_DIR" \
        --prepare-merge-integrity "$SRC_ROOT" "$TMP_DIR/decisions" "$TMP_DIR/hook-output" "$HOOK_APPROVALS" "$INTEGRITY_SNAPSHOT" > "$INTEGRITY_PLAN"
fi

CHANGED_FILES="$TMP_DIR/changed-files.txt"
rm -f "$SCRIPT_DIR/.merge-script.new"
run_merge_plan install "$DECISIONS" "$REPORT_EVENTS" "$CHANGED_FILES" "$SCRIPT_DIR/merge.generated.sh" "$DRY_RUN"
read -r ADDED UPDATED OVERWRITTEN PRESERVED UNCHANGED < "$TMP_DIR/install-counts"
if [[ -f "$SCRIPT_DIR/.merge-script.new" ]]; then SELF_UPDATE="$SCRIPT_DIR/.merge-script.new"; fi

if [[ -n "$EXPLICIT_OVERWRITE_LIST" ]]; then
    log "Checking for stale generated or explicitly managed files:"
else
    log "Checking for stale generated files:"
fi
EXPLICIT_LIST=0
if [[ -n "$EXPLICIT_OVERWRITE_LIST" ]]; then EXPLICIT_LIST=1; fi
STALE_CANDIDATES="$TMP_DIR/stale-candidates.txt"
run_merge_plan stale "$STALE_CANDIDATES" "$OVERWRITE_PATHS_FILE" "$EXPLICIT_LIST"
while IFS= read -r rel; do
    current="$PROJECT_DIR/$rel"
    if ! is_external_generated_output "$rel"; then
        log "  STALE $rel"
        STALE=$((STALE + 1))
        printf 'STALE\0%s\0' "$rel" >> "$REPORT_EVENTS"
        if [[ "$REMOVE_STALE" -eq 1 && "$DRY_RUN" -eq 0 ]]; then
            validate_relative_path "$rel" || {
                log_error "[SG_MERGE_INVALID_PATH] refusing to remove invalid path '$rel'"
                exit 1
            }
            rm -f "$current"
            REMOVED=$((REMOVED + 1))
        fi
    fi
done < "$STALE_CANDIDATES"
if [[ "$STALE" -eq 0 ]]; then
    log "  none"
elif [[ "$REMOVE_STALE" -eq 0 ]]; then
    log "  Stale files were not removed; use --remove-stale explicitly."
fi

if [[ -x "$MERGE_POST_HOOK" ]]; then
    if [[ "$DRY_RUN" -eq 0 && -f "$INTEGRITY_PLAN" ]]; then
        python3 -B "$INTEGRITY_CHECKER" --project "$PROJECT_DIR" \
            --capture-merge-post-inputs "$INTEGRITY_PLAN" > "$TMP_DIR/integrity-post-plan.json"
        mv "$TMP_DIR/integrity-post-plan.json" "$INTEGRITY_PLAN"
    fi
    log "Running the post-merge hook:"
    # Show the output of a long hook while it runs.
    set +e
    SERVICEGEN_MERGE_DRY_RUN="$DRY_RUN" \
    SERVICEGEN_PROJECT_DIR="$PROJECT_DIR" \
    SERVICEGEN_INCOMING_ROOT="$SRC_ROOT" \
    SERVICEGEN_MERGE_CHANGED_FILES="$CHANGED_FILES" \
        "$MERGE_POST_HOOK" "$PROJECT_DIR" "$SRC_ROOT" \
        2>&1 | while IFS= read -r line || [[ -n "$line" ]]; do
            log "    post-hook: $line"
        done
    POST_HOOK_STATUS="${PIPESTATUS[0]}"
    set -e
    if [[ "$POST_HOOK_STATUS" -ne 0 ]]; then
        log_error "[SG_MERGE_HOOK_FAILED] post-merge hook failed with exit code $POST_HOOK_STATUS"
        exit "$POST_HOOK_STATUS"
    fi
    POST_HOOKS=$((POST_HOOKS + 1))
fi

if [[ "$DRY_RUN" -eq 0 && -f "$SRC_ROOT/spec/task-baseline.json" && -f "$INTEGRITY_CHECKER" ]]; then
    python3 -B "$INTEGRITY_CHECKER" --project "$PROJECT_DIR" --refresh-task-baseline
fi

VALIDATOR="$SRC_ROOT/scripts/merge_validate.generated.py"
VALIDATION_STATUS=0
if [[ -f "$VALIDATOR" ]]; then
    validator_args=(
        --project "$PROJECT_DIR"
        --incoming "$SRC_ROOT"
        --overwrite-list "$ACTIVE_OVERWRITE_LIST"
    )
    if [[ "$DRY_RUN" -eq 0 ]]; then
        validator_args+=(--write-task)
    fi
    VALIDATOR_OUTPUT="$TMP_DIR/validator.log"
    python3 "$VALIDATOR" "${validator_args[@]}" > "$VALIDATOR_OUTPUT" 2>&1 || VALIDATION_STATUS=$?
    while IFS= read -r line || [[ -n "$line" ]]; do
        log "$line"
    done < "$VALIDATOR_OUTPUT"
fi

if [[ "$DRY_RUN" -eq 0 && -n "$SELF_UPDATE" ]]; then
    mv "$SELF_UPDATE" "$SCRIPT_DIR/merge.generated.sh"
fi

if [[ "$DRY_RUN" -eq 0 && "$VALIDATION_STATUS" -eq 0 && -f "$INTEGRITY_PLAN" ]]; then
    integrity_args=(--project "$PROJECT_DIR" --record-merge-integrity "$INTEGRITY_PLAN")
    if [[ "$POST_HOOKS" -gt 0 ]]; then integrity_args+=(--post-hook-ran); fi
    python3 -B "$INTEGRITY_CHECKER" "${integrity_args[@]}" || VALIDATION_STATUS=$?
fi

log ""
log "Merge report:"
log "  added: $ADDED"
log "  generated updated: $UPDATED"
log "  exception-list overwritten: $OVERWRITTEN"
log "  already up to date, not written: $UNCHANGED"
log "  user files preserved: $PRESERVED"
    log "  stale managed files: $STALE"
log "  stale files removed: $REMOVED"
log "  file hook overrides: $HOOK_OVERRIDES"
log "  post hooks executed: $POST_HOOKS"
if [[ "$DRY_RUN" -eq 1 ]]; then
    log "  mode: dry-run; project was not changed"
fi

if [[ -n "$REPORT_JSON" ]]; then
    python3 - \
        "$REPORT_JSON" "$REPORT_EVENTS" "$DRY_RUN" "$REMOVE_STALE" \
        "$ADDED" "$UPDATED" "$OVERWRITTEN" "$PRESERVED" "$STALE" \
        "$REMOVED" "$HOOK_OVERRIDES" "$POST_HOOKS" "$VALIDATION_STATUS" "$UNCHANGED" <<'PY'
import json
import os
import sys
from pathlib import Path

(
    report_path,
    events_path,
    dry_run,
    remove_stale,
    added,
    updated,
    overwritten,
    preserved,
    stale,
    removed,
    hook_overrides,
    post_hooks,
    validation_status,
    unchanged,
) = sys.argv[1:]
parts = Path(events_path).read_bytes().split(b"\0")
if parts and parts[-1] == b"":
    parts.pop()
if len(parts) % 2:
    raise SystemExit("invalid internal merge report event stream")
files = [
    {"action": parts[index].decode("utf-8"), "path": parts[index + 1].decode("utf-8")}
    for index in range(0, len(parts), 2)
]
status_code = int(validation_status)
payload = {
    "schemaVersion": "1.0",
    "operation": "merge-preview" if dry_run == "1" else "merge-apply",
    "status": "success" if status_code == 0 else "failed",
    "options": {
        "dryRun": dry_run == "1",
        "removeStale": remove_stale == "1",
    },
    "summary": {
        "added": int(added),
        "generatedUpdated": int(updated),
        "overwritten": int(overwritten),
        "preserved": int(preserved),
        "unchanged": int(unchanged),
        "stale": int(stale),
        "removed": int(removed),
        "fileHookOverrides": int(hook_overrides),
        "postHooksExecuted": int(post_hooks),
    },
    "files": files,
    "validationExitCode": status_code,
}
target = Path(report_path)
target.parent.mkdir(parents=True, exist_ok=True)
temporary = target.with_name(f".{target.name}.tmp.{os.getpid()}")
temporary.write_text(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n")
temporary.replace(target)
PY
fi

if [[ "$VALIDATION_STATUS" -ne 0 ]]; then
    exit "$VALIDATION_STATUS"
fi