# Review: WorkflowJobEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-workflow.WorkflowJobEndpointSource.md` |
| Subject | `automationservice/internal/functions/workflow/workflowjobendpointsource.go` |
| Identity | `automationservice/golang/workflow/WorkflowJobEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/workflow/workflowjobendpointsource.go:33` "func MakeWorkflowJobEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *WorkflowJobEndpointSourceDependencies) (*WorkflowJobEndpointSource, error) {" / `automationservice/internal/functions/workflow/workflowjobendpointsource.go:31` "type WorkflowJobEndpointSourceDependencies struct{}" / `automationservice/internal/functions/workflow/workflowjobendpointsource.go:34` "return &WorkflowJobEndpointSource{}, nil" — `subject:ab6dedcaebe1 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/workflow/workflowjobendpointsource.go:33` "func MakeWorkflowJobEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *WorkflowJobEndpointSourceDependencies) (*WorkflowJobEndpointSource, error) {" / `automationservice/internal/app/makers.generated.go:300` "return workflow.MakeWorkflowJobEndpointSource(ctx, cfg, env, nil)" — `subject:ab6dedcaebe1 rule:dbc8eaff63e2`
