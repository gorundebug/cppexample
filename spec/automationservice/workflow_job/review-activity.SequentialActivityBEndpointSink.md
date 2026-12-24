# Review: SequentialActivityBEndpointSink

| Field | Value |
|-------|-------|
| Task | `task-activity.SequentialActivityBEndpointSink.md` |
| Subject | `automationservice/internal/functions/activity/sequentialactivitybendpointsink.go` |
| Identity | `automationservice/golang/activity/SequentialActivityBEndpointSink/sink` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/sequentialactivitybendpointsink.go:36` "func MakeSequentialActivityBEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *SequentialActivityBEndpointSinkDependencies) (*SequentialActivityBEndpointSink, error) {" / `automationservice/internal/functions/activity/sequentialactivitybendpointsink.go:34` "type SequentialActivityBEndpointSinkDependencies struct{}" / `automationservice/internal/functions/activity/sequentialactivitybendpointsink.go:37` "return &SequentialActivityBEndpointSink{}, nil" — `subject:6abc88f911be rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/sequentialactivitybendpointsink.go:36` "func MakeSequentialActivityBEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *SequentialActivityBEndpointSinkDependencies) (*SequentialActivityBEndpointSink, error) {" / `automationservice/internal/app/makers.generated.go:365` "return activity.MakeSequentialActivityBEndpointSink(ctx, cfg, env, nil)" — `subject:6abc88f911be rule:dbc8eaff63e2`
