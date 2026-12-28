# Task: `LocalScheduleSource`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Go` |
| Kind | `schedule-source` |
| File | `automationservice/internal/functions/cron/localschedulesource.go` |
| Service | `Automation Service` |


## Behaviour

Create a job message for the local scheduled firing: the word local, the schedule ID and the trigger ID, joined by colons.





## Stream types
- Emits into graph: `string`
- Error: `error`

## Checklist

- [x] Read `servicegen://semantics/local-scheduling` for the `schedule-source` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Go` section
- [x] Open `automationservice/internal/functions/cron/localschedulesource.go` and preserve its generated contract
- [x] Implement the Go function and propagate the received `context.Context`
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions for this function in an existing test file that fits, or in a new one
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/golang/cron/LocalScheduleSource/source"` and record answers through the checker (task ledger `review-cron.LocalScheduleSource.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/submit_automation_jobs/task-cron.LocalScheduleSource.md — LocalScheduleSource — Go — done`