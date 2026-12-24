# Review: SequentialActivityAEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-activity.SequentialActivityAEndpointSource.md` |
| Subject | `automationservice/internal/functions/activity/sequentialactivityaendpointsource.go` |
| Identity | `automationservice/golang/activity/SequentialActivityAEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/sequentialactivityaendpointsource.go:33` "func MakeSequentialActivityAEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *SequentialActivityAEndpointSourceDependencies) (*SequentialActivityAEndpointSource, error) {" / `automationservice/internal/functions/activity/sequentialactivityaendpointsource.go:31` "type SequentialActivityAEndpointSourceDependencies struct{}" / `automationservice/internal/functions/activity/sequentialactivityaendpointsource.go:34` "return &SequentialActivityAEndpointSource{}, nil" — `subject:e995eccc572e rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/sequentialactivityaendpointsource.go:33` "func MakeSequentialActivityAEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *SequentialActivityAEndpointSourceDependencies) (*SequentialActivityAEndpointSource, error) {" / `automationservice/internal/app/makers.generated.go:276` "return activity.MakeSequentialActivityAEndpointSource(ctx, cfg, env, nil)" — `subject:e995eccc572e rule:dbc8eaff63e2`
