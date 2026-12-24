# Task: `ProcessSequentialActivityA`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Go` |
| Kind | `map` |
| File | `automationservice/internal/functions/automation/processsequentialactivitya.go` |
| Test | `automationservice/internal/functions/automation/processsequentialactivitya_test.go` |
| Service | `Automation Service` |


## Behaviour

Return sequential Activity A's typed result to its Temporal sink.





## Stream types
- Input: `string`
- Output: `string`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `map` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Go` section
- [x] Open `automationservice/internal/functions/automation/processsequentialactivitya.go` and preserve its generated contract
- [x] Implement the Go function and propagate the received `context.Context`
- [x] Run `make test`
- [x] Implement meaningful assertions in `automationservice/internal/functions/automation/processsequentialactivitya_test.go`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/golang/automation/ProcessSequentialActivityA/operator"` and record answers through the checker (task ledger `review-automation.ProcessSequentialActivityA.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/sequential_activity_a/task-automation.ProcessSequentialActivityA.md — ProcessSequentialActivityA — Go — done`