# Review: SequentialActivityBEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-activity.SequentialActivityBEndpointSource.md` |
| Subject | `automationservice/internal/functions/activity/sequentialactivitybendpointsource.go` |
| Identity | `automationservice/golang/activity/SequentialActivityBEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/sequentialactivitybendpointsource.go:33` "func MakeSequentialActivityBEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *SequentialActivityBEndpointSourceDependencies) (*SequentialActivityBEndpointSource, error) {" / `automationservice/internal/functions/activity/sequentialactivitybendpointsource.go:31` "type SequentialActivityBEndpointSourceDependencies struct{}" / `automationservice/internal/functions/activity/sequentialactivitybendpointsource.go:34` "return &SequentialActivityBEndpointSource{}, nil" — `subject:6305b720c0fe rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/sequentialactivitybendpointsource.go:33` "func MakeSequentialActivityBEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *SequentialActivityBEndpointSourceDependencies) (*SequentialActivityBEndpointSource, error) {" / `automationservice/internal/app/makers.generated.go:284` "return activity.MakeSequentialActivityBEndpointSource(ctx, cfg, env, nil)" — `subject:6305b720c0fe rule:dbc8eaff63e2`
