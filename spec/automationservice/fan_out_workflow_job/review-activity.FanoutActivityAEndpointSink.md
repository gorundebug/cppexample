# Review: FanoutActivityAEndpointSink

| Field | Value |
|-------|-------|
| Task | `task-activity.FanoutActivityAEndpointSink.md` |
| Subject | `automationservice/internal/functions/activity/fanoutactivityaendpointsink.go` |
| Identity | `automationservice/golang/activity/FanoutActivityAEndpointSink/sink` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/fanoutactivityaendpointsink.go:36` "func MakeFanoutActivityAEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityAEndpointSinkDependencies) (*FanoutActivityAEndpointSink, error) {" / `automationservice/internal/functions/activity/fanoutactivityaendpointsink.go:34` "type FanoutActivityAEndpointSinkDependencies struct{}" / `automationservice/internal/functions/activity/fanoutactivityaendpointsink.go:37` "return &FanoutActivityAEndpointSink{}, nil" — `subject:d0083b15d305 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/fanoutactivityaendpointsink.go:36` "func MakeFanoutActivityAEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityAEndpointSinkDependencies) (*FanoutActivityAEndpointSink, error) {" / `automationservice/internal/app/makers.generated.go:309` "return activity.MakeFanoutActivityAEndpointSink(ctx, cfg, env, nil)" — `subject:d0083b15d305 rule:dbc8eaff63e2`
