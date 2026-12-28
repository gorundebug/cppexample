# Task: `FanoutWorkflowJobEndpointSink`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `Go` |
| Kind | `temporal-sink` |
| File | `automationservice/internal/functions/workflow/fanoutworkflowjobendpointsink.go` |
| Service | `Automation Service` |


## Behaviour

Start one automation job as a fan-out Temporal Workflow, which returns no result.
Use the stream ID as the job identity and pass the job through unchanged.





## Stream types
- Input: `string`
- Output: `string`
- Error: `error`

## Checklist

- [x] Read `servicegen://semantics/temporal-orchestration` for the `temporal-sink` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `Go` section
- [x] Open `automationservice/internal/functions/workflow/fanoutworkflowjobendpointsink.go` and preserve its generated contract
- [x] Implement the Go function and propagate the received `context.Context`
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions for this function in an existing test file that fits, or in a new one
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task automationservice/golang/workflow/FanoutWorkflowJobEndpointSink/sink"` and record answers through the checker (task ledger `review-workflow.FanoutWorkflowJobEndpointSink.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] automationservice/submit_automation_jobs/task-workflow.FanoutWorkflowJobEndpointSink.md — FanoutWorkflowJobEndpointSink — Go — done`