# Task 28/36: `ScheduledActivityPause`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Go` |
| Kind | `delay` |
| File | `automationservice/internal/functions/automation/scheduledactivitypause.go` |
| Test | `automationservice/internal/functions/automation/scheduledactivitypause_test.go` |
| Service | `Automation Service` |


## Behaviour

Apply the ordinary local Delay inside an Activity started by Temporal Schedule.





## Stream types
- Input: `string`
- Output: `string`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `Go` section
- [x] Open `automationservice/internal/functions/automation/scheduledactivitypause.go` and preserve its generated contract
- [x] Implement the Go function and propagate the received `context.Context`
- [x] Run `make test`
- [x] Implement meaningful assertions in `automationservice/internal/functions/automation/scheduledactivitypause_test.go`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] automationservice/task28.md — ScheduledActivityPause — Go — done`