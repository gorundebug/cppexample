# Task: `ObserveFanoutActivityB`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Go` |
| Kind | `map` |
| File | `automationservice/internal/functions/automation/observefanoutactivityb.go` |
| Test | `automationservice/internal/functions/automation/observefanoutactivityb_test.go` |
| Service | `Automation Service` |


## Behaviour

Observe the typed result returned by the Activity B fan-out branch.





## Stream types
- Input: `string`
- Output: `string`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `map` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Go` section
- [x] Open `automationservice/internal/functions/automation/observefanoutactivityb.go` and preserve its generated contract
- [x] Implement the Go function and propagate the received `context.Context`
- [x] Run `make test`
- [x] Implement meaningful assertions in `automationservice/internal/functions/automation/observefanoutactivityb_test.go`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/golang/automation/ObserveFanoutActivityB/operator"` and record answers through the checker (task ledger `review-automation.ObserveFanoutActivityB.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/fan_out_workflow_job/task-automation.ObserveFanoutActivityB.md — ObserveFanoutActivityB — Go — done`