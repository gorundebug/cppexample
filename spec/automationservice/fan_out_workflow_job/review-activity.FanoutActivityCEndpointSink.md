# Review: FanoutActivityCEndpointSink

| Field | Value |
|-------|-------|
| Task | `task-activity.FanoutActivityCEndpointSink.md` |
| Subject | `automationservice/internal/functions/activity/fanoutactivitycendpointsink.go` |
| Identity | `automationservice/golang/activity/FanoutActivityCEndpointSink/sink` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/fanoutactivitycendpointsink.go:36` "func MakeFanoutActivityCEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityCEndpointSinkDependencies) (*FanoutActivityCEndpointSink, error) {" / `automationservice/internal/functions/activity/fanoutactivitycendpointsink.go:34` "type FanoutActivityCEndpointSinkDependencies struct{}" / `automationservice/internal/functions/activity/fanoutactivitycendpointsink.go:37` "return &FanoutActivityCEndpointSink{}, nil" — `subject:a3ad7cd40213 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/fanoutactivitycendpointsink.go:36` "func MakeFanoutActivityCEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityCEndpointSinkDependencies) (*FanoutActivityCEndpointSink, error) {" / `automationservice/internal/app/makers.generated.go:325` "return activity.MakeFanoutActivityCEndpointSink(ctx, cfg, env, nil)" — `subject:a3ad7cd40213 rule:dbc8eaff63e2`
