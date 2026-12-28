# Review: WorkflowJobEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-workflow.WorkflowJobEndpointSource.md` |
| Subject | `automationservice/internal/functions/workflow/workflowjobendpointsource.go` |
| Identity | `automationservice/golang/workflow/WorkflowJobEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/workflow/workflowjobendpointsource.go:36` "func MakeWorkflowJobEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *WorkflowJobEndpointSourceDependencies) (*WorkflowJobEndpointSource, error) {" / `automationservice/internal/functions/workflow/workflowjobendpointsource.go:34` "type WorkflowJobEndpointSourceDependencies struct{}" / `automationservice/internal/functions/workflow/workflowjobendpointsource.go:37` "return &WorkflowJobEndpointSource{}, nil" — `subject:67925595c1fe rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/workflow/workflowjobendpointsource.go:36` "func MakeWorkflowJobEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *WorkflowJobEndpointSourceDependencies) (*WorkflowJobEndpointSource, error) {" / `automationservice/internal/app/makers.generated.go:300` "return workflow.MakeWorkflowJobEndpointSource(ctx, cfg, env, nil)" — `subject:67925595c1fe rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/internal/functions/workflow/workflowjobendpointsource.go:27` "sc.Collect(ctx, value)" — "Nothing described is missing: the received job enters the graph unchanged and the runtime returns the result; the stream ID is chosen on the sending side." — `subject:b340eb597dc8 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/internal/functions/workflow/endpoint_lifecycle_test.go:33` "require.Equal(t, []string{\"canonical-job\"}, values)" — "endpoint_lifecycle_test.go: unchanged and current; checks that the job reaches the pipeline unchanged with the same context, and that a failed request adds nothing." — `subject:b547ab72da00 rule:0216d2d38799`
