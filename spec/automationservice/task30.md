# Task 30/36: `WorkflowPause`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Go` |
| Kind | `delay` |
| File | `automationservice/internal/functions/automation/workflowpause.go` |
| Test | `automationservice/internal/functions/automation/workflowpause_test.go` |
| Service | `Automation Service` |


## Behaviour

Use the same Delay contract backed by the Temporal Workflow timer.





## Stream types
- Input: `string`
- Output: `string`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `Go` section
- [x] Open `automationservice/internal/functions/automation/workflowpause.go` and preserve its generated contract
- [x] Implement the Go function and propagate the received `context.Context`
- [x] Run `make test`
- [x] Implement meaningful assertions in `automationservice/internal/functions/automation/workflowpause_test.go`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] automationservice/task30.md — WorkflowPause — Go — done`