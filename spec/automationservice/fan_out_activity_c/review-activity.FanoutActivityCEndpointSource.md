# Review: FanoutActivityCEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-activity.FanoutActivityCEndpointSource.md` |
| Subject | `automationservice/internal/functions/activity/fanoutactivitycendpointsource.go` |
| Identity | `automationservice/golang/activity/FanoutActivityCEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/fanoutactivitycendpointsource.go:33` "func MakeFanoutActivityCEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityCEndpointSourceDependencies) (*FanoutActivityCEndpointSource, error) {" / `automationservice/internal/functions/activity/fanoutactivitycendpointsource.go:31` "type FanoutActivityCEndpointSourceDependencies struct{}" / `automationservice/internal/functions/activity/fanoutactivitycendpointsource.go:34` "return &FanoutActivityCEndpointSource{}, nil" — `subject:118c5e74f205 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/fanoutactivitycendpointsource.go:33` "func MakeFanoutActivityCEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityCEndpointSourceDependencies) (*FanoutActivityCEndpointSource, error) {" / `automationservice/internal/app/makers.generated.go:244` "return activity.MakeFanoutActivityCEndpointSource(ctx, cfg, env, nil)" — `subject:118c5e74f205 rule:dbc8eaff63e2`
