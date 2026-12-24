# Review: FanoutActivityAEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-activity.FanoutActivityAEndpointSource.md` |
| Subject | `automationservice/internal/functions/activity/fanoutactivityaendpointsource.go` |
| Identity | `automationservice/golang/activity/FanoutActivityAEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/fanoutactivityaendpointsource.go:33` "func MakeFanoutActivityAEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityAEndpointSourceDependencies) (*FanoutActivityAEndpointSource, error) {" / `automationservice/internal/functions/activity/fanoutactivityaendpointsource.go:31` "type FanoutActivityAEndpointSourceDependencies struct{}" / `automationservice/internal/functions/activity/fanoutactivityaendpointsource.go:34` "return &FanoutActivityAEndpointSource{}, nil" — `subject:50ee24de6afd rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/fanoutactivityaendpointsource.go:33` "func MakeFanoutActivityAEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityAEndpointSourceDependencies) (*FanoutActivityAEndpointSource, error) {" / `automationservice/internal/app/makers.generated.go:228` "return activity.MakeFanoutActivityAEndpointSource(ctx, cfg, env, nil)" — `subject:50ee24de6afd rule:dbc8eaff63e2`
