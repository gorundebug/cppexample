# Task 32/36: `FanoutWorkflowJobEndpointSink`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Go` |
| Kind | `temporal-sink` |
| File | `automationservice/internal/functions/workflow/fanoutworkflowjobendpointsink.go` |
| Service | `Automation Service` |





## Stream types
- Input: `string`
- Output: `string`
- Error: `error`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `Go` section
- [x] Open `automationservice/internal/functions/workflow/fanoutworkflowjobendpointsink.go` and preserve its generated contract
- [x] Implement the Go function and propagate the received `context.Context`
- [x] Run `make test`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] automationservice/task32.md — FanoutWorkflowJobEndpointSink — Go — done`