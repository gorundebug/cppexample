# Starting Prompt — `Example`

You are implementing business logic for the **Example** project.

---

## Before you start

1. Read **[`spec/rules.md`](rules.md)** in full — it contains hard constraints you must not violate.
2. Open **[`spec/progress.md`](progress.md)** and identify which tasks are already marked `[x]`.
3. Run `make architecture-check` to inspect the model, implementation and task status.
4. Identify the tasks affected by the requested change. Follow [the implementation order](implementation-order.md), then the order files in each service and pipeline. For complete project implementation, work through all pending tasks in that sequence: `make next-task` shows them one by one.

## Workflow

- Read and follow the relevant task checklists. Complete each task before you start the next one. Tasks that only work together may be completed with one command.
- Preserve the generated contracts and use the standard project commands.
- Check the manual checklist items as they are satisfied. Use the implementation-order files to choose a task and copy its exact project-relative `path` from `spec/tasks.generated.json` into `TASK_PATH`. Filenames use `task-<package>.<FunctionName>.md`, or `task-<FunctionName>.md` without a package. A repeated per-use task may include a placement suffix. Use
  `make architecture-check ARCHITECTURE_CHECK_ARGS="--verify-task $TASK_PATH"`
  to run the task's required checks and record their evidence. Multiple task paths may be specified.
- Run `make architecture-check` again before claiming completion. Resolve errors and report any review items.

---

## Project location

```
example/
```

Quick orientation:

```bash
# List all task files
find example/spec -name 'task*.md' -print

# Check what is already done
cat example/spec/progress.md

# Language-specific commands are listed in rules.md and in every task.
```

---

## Key constraints (summary — full list in `rules.md`)

- **Preserve generated ownership.** Extend through supported user-owned files and hooks.
- **Use the build, generation and test commands from the task's language section.**
- **Record verified task completion** using the generated task verification command.

---

Start by reading `spec/rules.md`, then inspect the tasks affected by the requested change.