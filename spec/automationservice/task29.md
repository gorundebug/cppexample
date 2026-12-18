# Task 29/36: `ScheduledWorkflowPause`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Go` |
| Kind | `delay` |
| File | `automationservice/internal/functions/automation/scheduledworkflowpause.go` |
| Test | `automationservice/internal/functions/automation/scheduledworkflowpause_test.go` |
| Service | `Automation Service` |


## Behaviour

Use the official Temporal Workflow timer for a scheduled Workflow.





## Stream types
- Input: `string`
- Output: `string`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `Go` section
- [x] Open `automationservice/internal/functions/automation/scheduledworkflowpause.go` and preserve its generated contract
- [x] Implement the Go function and propagate the received `context.Context`
- [x] Run `make test`
- [x] Implement meaningful assertions in `automationservice/internal/functions/automation/scheduledworkflowpause_test.go`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] automationservice/task29.md — ScheduledWorkflowPause — Go — done`