# Task: `FanoutActivityBEndpointSink`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Go` |
| Kind | `temporal-sink` |
| File | `automationservice/internal/functions/activity/fanoutactivitybendpointsink.go` |
| Service | `Automation Service` |





## Stream types
- Input: `string`
- Output: `string`
- Error: `error`

## Checklist

- [x] Read `servicegen://semantics/temporal-orchestration` for the `temporal-sink` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Go` section
- [x] Open `automationservice/internal/functions/activity/fanoutactivitybendpointsink.go` and preserve its generated contract
- [x] Implement the Go function and propagate the received `context.Context`
- [x] Run `make test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/golang/activity/FanoutActivityBEndpointSink/sink"` and record answers through the checker (task ledger `review-activity.FanoutActivityBEndpointSink.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/fan_out_workflow_job/task-activity.FanoutActivityBEndpointSink.md — FanoutActivityBEndpointSink — Go — done`