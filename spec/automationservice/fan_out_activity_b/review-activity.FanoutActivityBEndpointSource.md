# Review: FanoutActivityBEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-activity.FanoutActivityBEndpointSource.md` |
| Subject | `automationservice/internal/functions/activity/fanoutactivitybendpointsource.go` |
| Identity | `automationservice/golang/activity/FanoutActivityBEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/fanoutactivitybendpointsource.go:33` "func MakeFanoutActivityBEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityBEndpointSourceDependencies) (*FanoutActivityBEndpointSource, error) {" / `automationservice/internal/functions/activity/fanoutactivitybendpointsource.go:31` "type FanoutActivityBEndpointSourceDependencies struct{}" / `automationservice/internal/functions/activity/fanoutactivitybendpointsource.go:34` "return &FanoutActivityBEndpointSource{}, nil" — `subject:4668d5fde143 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/fanoutactivitybendpointsource.go:33` "func MakeFanoutActivityBEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityBEndpointSourceDependencies) (*FanoutActivityBEndpointSource, error) {" / `automationservice/internal/app/makers.generated.go:236` "return activity.MakeFanoutActivityBEndpointSource(ctx, cfg, env, nil)" — `subject:4668d5fde143 rule:dbc8eaff63e2`
