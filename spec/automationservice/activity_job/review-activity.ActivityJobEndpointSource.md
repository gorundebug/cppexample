# Review: ActivityJobEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-activity.ActivityJobEndpointSource.md` |
| Subject | `automationservice/internal/functions/activity/activityjobendpointsource.go` |
| Identity | `automationservice/golang/activity/ActivityJobEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/activityjobendpointsource.go:33` "func MakeActivityJobEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *ActivityJobEndpointSourceDependencies) (*ActivityJobEndpointSource, error) {" / `automationservice/internal/functions/activity/activityjobendpointsource.go:31` "type ActivityJobEndpointSourceDependencies struct{}" / `automationservice/internal/functions/activity/activityjobendpointsource.go:34` "return &ActivityJobEndpointSource{}, nil" — `subject:0ee280513470 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/activityjobendpointsource.go:33` "func MakeActivityJobEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *ActivityJobEndpointSourceDependencies) (*ActivityJobEndpointSource, error) {" / `automationservice/internal/app/makers.generated.go:220` "return activity.MakeActivityJobEndpointSource(ctx, cfg, env, nil)" — `subject:0ee280513470 rule:dbc8eaff63e2`
