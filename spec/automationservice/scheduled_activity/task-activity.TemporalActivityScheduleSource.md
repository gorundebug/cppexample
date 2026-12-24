# Task: `TemporalActivityScheduleSource`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Go` |
| Kind | `temporal-source` |
| File | `automationservice/internal/functions/activity/temporalactivityschedulesource.go` |
| Service | `Automation Service` |


## Behaviour

Create an Activity job message identifying the durable scheduled firing.





## Stream types
- Emits into graph: `string`
- Receives graph result: `string`
- Error: `error`

## Checklist

- [x] Read `servicegen://semantics/temporal-orchestration` for the `temporal-source` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Go` section
- [x] Open `automationservice/internal/functions/activity/temporalactivityschedulesource.go` and preserve its generated contract
- [x] Implement the Go function and propagate the received `context.Context`
- [x] Run `make test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/golang/activity/TemporalActivityScheduleSource/source"` and record answers through the checker (task ledger `review-activity.TemporalActivityScheduleSource.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/scheduled_activity/task-activity.TemporalActivityScheduleSource.md — TemporalActivityScheduleSource — Go — done`