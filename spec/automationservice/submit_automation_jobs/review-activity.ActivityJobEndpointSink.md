# Review: ActivityJobEndpointSink

| Field | Value |
|-------|-------|
| Task | `task-activity.ActivityJobEndpointSink.md` |
| Subject | `automationservice/internal/functions/activity/activityjobendpointsink.go` |
| Identity | `automationservice/golang/activity/ActivityJobEndpointSink/sink` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/activityjobendpointsink.go:36` "func MakeActivityJobEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *ActivityJobEndpointSinkDependencies) (*ActivityJobEndpointSink, error) {" / `automationservice/internal/functions/activity/activityjobendpointsink.go:34` "type ActivityJobEndpointSinkDependencies struct{}" / `automationservice/internal/functions/activity/activityjobendpointsink.go:37` "return &ActivityJobEndpointSink{}, nil" — `subject:5aaf633501de rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/activityjobendpointsink.go:36` "func MakeActivityJobEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *ActivityJobEndpointSinkDependencies) (*ActivityJobEndpointSink, error) {" / `automationservice/internal/app/makers.generated.go:333` "return activity.MakeActivityJobEndpointSink(ctx, cfg, env, nil)" — `subject:5aaf633501de rule:dbc8eaff63e2`
