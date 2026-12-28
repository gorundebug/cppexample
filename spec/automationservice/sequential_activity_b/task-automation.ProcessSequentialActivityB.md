# Task: `ProcessSequentialActivityB`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Go` |
| Kind | `map` |
| File | `automationservice/internal/functions/automation/processsequentialactivityb.go` |
| Test | `automationservice/internal/functions/automation/processsequentialactivityb_test.go` |
| Service | `Automation Service` |


## Behaviour

Return the job prefixed with sequential:b: as the result of Activity B.





## Stream types
- Input: `string`
- Output: `string`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `map` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Go` section
- [x] Open `automationservice/internal/functions/automation/processsequentialactivityb.go` and preserve its generated contract
- [x] Implement the Go function and propagate the received `context.Context`
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `automationservice/internal/functions/automation/processsequentialactivityb_test.go`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/golang/automation/ProcessSequentialActivityB/operator"` and record answers through the checker (task ledger `review-automation.ProcessSequentialActivityB.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/sequential_activity_b/task-automation.ProcessSequentialActivityB.md — ProcessSequentialActivityB — Go — done`