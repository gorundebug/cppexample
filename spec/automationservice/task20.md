# Task 20/36: `ProcessFanoutActivityA`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Go` |
| Kind | `map` |
| File | `automationservice/internal/functions/automation/processfanoutactivitya.go` |
| Test | `automationservice/internal/functions/automation/processfanoutactivitya_test.go` |
| Service | `Automation Service` |


## Behaviour

Return Activity A's typed result before the Workflow Split.





## Stream types
- Input: `string`
- Output: `string`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `Go` section
- [x] Open `automationservice/internal/functions/automation/processfanoutactivitya.go` and preserve its generated contract
- [x] Implement the Go function and propagate the received `context.Context`
- [x] Run `make test`
- [x] Implement meaningful assertions in `automationservice/internal/functions/automation/processfanoutactivitya_test.go`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] automationservice/task20.md — ProcessFanoutActivityA — Go — done`