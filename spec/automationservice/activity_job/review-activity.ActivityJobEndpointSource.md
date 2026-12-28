# Review: ActivityJobEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-activity.ActivityJobEndpointSource.md` |
| Subject | `automationservice/internal/functions/activity/activityjobendpointsource.go` |
| Identity | `automationservice/golang/activity/ActivityJobEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/activityjobendpointsource.go:36` "func MakeActivityJobEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *ActivityJobEndpointSourceDependencies) (*ActivityJobEndpointSource, error) {" / `automationservice/internal/functions/activity/activityjobendpointsource.go:34` "type ActivityJobEndpointSourceDependencies struct{}" / `automationservice/internal/functions/activity/activityjobendpointsource.go:37` "return &ActivityJobEndpointSource{}, nil" — `subject:474b18451c6d rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/activityjobendpointsource.go:36` "func MakeActivityJobEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *ActivityJobEndpointSourceDependencies) (*ActivityJobEndpointSource, error) {" / `automationservice/internal/app/makers.generated.go:220` "return activity.MakeActivityJobEndpointSource(ctx, cfg, env, nil)" — `subject:474b18451c6d rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/internal/functions/activity/activityjobendpointsource.go:27` "sc.Collect(ctx, value)" — "Nothing described is missing: the received job enters the graph unchanged and the runtime returns the result; the stream ID is chosen on the sending side." — `subject:61fee795e93b rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/internal/functions/activity/endpoint_lifecycle_test.go:33` "require.Equal(t, []string{\"canonical-job\"}, values)" — "endpoint_lifecycle_test.go: unchanged and current; checks that the job reaches the pipeline unchanged with the same context, and that a failed request adds nothing." — `subject:52b211825ffe rule:0216d2d38799`
