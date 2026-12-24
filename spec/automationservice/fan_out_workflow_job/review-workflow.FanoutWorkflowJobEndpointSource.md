# Review: FanoutWorkflowJobEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-workflow.FanoutWorkflowJobEndpointSource.md` |
| Subject | `automationservice/internal/functions/workflow/fanoutworkflowjobendpointsource.go` |
| Identity | `automationservice/golang/workflow/FanoutWorkflowJobEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/workflow/fanoutworkflowjobendpointsource.go:33` "func MakeFanoutWorkflowJobEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutWorkflowJobEndpointSourceDependencies) (*FanoutWorkflowJobEndpointSource, error) {" / `automationservice/internal/functions/workflow/fanoutworkflowjobendpointsource.go:31` "type FanoutWorkflowJobEndpointSourceDependencies struct{}" / `automationservice/internal/functions/workflow/fanoutworkflowjobendpointsource.go:34` "return &FanoutWorkflowJobEndpointSource{}, nil" — `subject:0777f89402b4 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/workflow/fanoutworkflowjobendpointsource.go:33` "func MakeFanoutWorkflowJobEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutWorkflowJobEndpointSourceDependencies) (*FanoutWorkflowJobEndpointSource, error) {" / `automationservice/internal/app/makers.generated.go:252` "return workflow.MakeFanoutWorkflowJobEndpointSource(ctx, cfg, env, nil)" — `subject:0777f89402b4 rule:dbc8eaff63e2`
