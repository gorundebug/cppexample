# Review: FanoutActivityBEndpointSink

| Field | Value |
|-------|-------|
| Task | `task-activity.FanoutActivityBEndpointSink.md` |
| Subject | `automationservice/internal/functions/activity/fanoutactivitybendpointsink.go` |
| Identity | `automationservice/golang/activity/FanoutActivityBEndpointSink/sink` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/fanoutactivitybendpointsink.go:36` "func MakeFanoutActivityBEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityBEndpointSinkDependencies) (*FanoutActivityBEndpointSink, error) {" / `automationservice/internal/functions/activity/fanoutactivitybendpointsink.go:34` "type FanoutActivityBEndpointSinkDependencies struct{}" / `automationservice/internal/functions/activity/fanoutactivitybendpointsink.go:37` "return &FanoutActivityBEndpointSink{}, nil" — `subject:90f182e26bd2 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/fanoutactivitybendpointsink.go:36` "func MakeFanoutActivityBEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityBEndpointSinkDependencies) (*FanoutActivityBEndpointSink, error) {" / `automationservice/internal/app/makers.generated.go:317` "return activity.MakeFanoutActivityBEndpointSink(ctx, cfg, env, nil)" — `subject:90f182e26bd2 rule:dbc8eaff63e2`
