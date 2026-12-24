# Review: FanoutWorkflowJobEndpointSink

| Field | Value |
|-------|-------|
| Task | `task-workflow.FanoutWorkflowJobEndpointSink.md` |
| Subject | `automationservice/internal/functions/workflow/fanoutworkflowjobendpointsink.go` |
| Identity | `automationservice/golang/workflow/FanoutWorkflowJobEndpointSink/sink` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/workflow/fanoutworkflowjobendpointsink.go:36` "func MakeFanoutWorkflowJobEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutWorkflowJobEndpointSinkDependencies) (*FanoutWorkflowJobEndpointSink, error) {" / `automationservice/internal/functions/workflow/fanoutworkflowjobendpointsink.go:34` "type FanoutWorkflowJobEndpointSinkDependencies struct{}" / `automationservice/internal/functions/workflow/fanoutworkflowjobendpointsink.go:37` "return &FanoutWorkflowJobEndpointSink{}, nil" — `subject:f7ffecaaa754 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/workflow/fanoutworkflowjobendpointsink.go:36` "func MakeFanoutWorkflowJobEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutWorkflowJobEndpointSinkDependencies) (*FanoutWorkflowJobEndpointSink, error) {" / `automationservice/internal/app/makers.generated.go:341` "return workflow.MakeFanoutWorkflowJobEndpointSink(ctx, cfg, env, nil)" — `subject:f7ffecaaa754 rule:dbc8eaff63e2`
