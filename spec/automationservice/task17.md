# Task 17/36: `ObserveFanoutActivityC`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Go` |
| Kind | `map` |
| File | `automationservice/internal/functions/automation/observefanoutactivityc.go` |
| Test | `automationservice/internal/functions/automation/observefanoutactivityc_test.go` |
| Service | `Automation Service` |


## Behaviour

Observe the typed result returned by the Activity C fan-out branch.





## Stream types
- Input: `string`
- Output: `string`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `Go` section
- [x] Open `automationservice/internal/functions/automation/observefanoutactivityc.go` and preserve its generated contract
- [x] Implement the Go function and propagate the received `context.Context`
- [x] Run `make test`
- [x] Implement meaningful assertions in `automationservice/internal/functions/automation/observefanoutactivityc_test.go`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] automationservice/task17.md — ObserveFanoutActivityC — Go — done`