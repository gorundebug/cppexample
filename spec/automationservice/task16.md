# Task 16/36: `ObserveFanoutActivityB`

> Rules: [`spec/rules.md`](../rules.md)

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

- [x] Read [`spec/rules.md`](../rules.md), especially the `Go` section
- [x] Open `automationservice/internal/functions/automation/observefanoutactivityb.go` and preserve its generated contract
- [x] Implement the Go function and propagate the received `context.Context`
- [x] Run `make test`
- [x] Implement meaningful assertions in `automationservice/internal/functions/automation/observefanoutactivityb_test.go`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] automationservice/task16.md — ObserveFanoutActivityB — Go — done`