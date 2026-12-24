# Review: WorkflowJobEndpointSink

| Field | Value |
|-------|-------|
| Task | `task-workflow.WorkflowJobEndpointSink.md` |
| Subject | `automationservice/internal/functions/workflow/workflowjobendpointsink.go` |
| Identity | `automationservice/golang/workflow/WorkflowJobEndpointSink/sink` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/workflow/workflowjobendpointsink.go:36` "func MakeWorkflowJobEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *WorkflowJobEndpointSinkDependencies) (*WorkflowJobEndpointSink, error) {" / `automationservice/internal/functions/workflow/workflowjobendpointsink.go:34` "type WorkflowJobEndpointSinkDependencies struct{}" / `automationservice/internal/functions/workflow/workflowjobendpointsink.go:37` "return &WorkflowJobEndpointSink{}, nil" — `subject:ec6c91846a86 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/workflow/workflowjobendpointsink.go:36` "func MakeWorkflowJobEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *WorkflowJobEndpointSinkDependencies) (*WorkflowJobEndpointSink, error) {" / `automationservice/internal/app/makers.generated.go:349` "return workflow.MakeWorkflowJobEndpointSink(ctx, cfg, env, nil)" — `subject:ec6c91846a86 rule:dbc8eaff63e2`
