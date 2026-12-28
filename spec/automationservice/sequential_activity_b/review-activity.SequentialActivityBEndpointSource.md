# Review: SequentialActivityBEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-activity.SequentialActivityBEndpointSource.md` |
| Subject | `automationservice/internal/functions/activity/sequentialactivitybendpointsource.go` |
| Identity | `automationservice/golang/activity/SequentialActivityBEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/sequentialactivitybendpointsource.go:36` "func MakeSequentialActivityBEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *SequentialActivityBEndpointSourceDependencies) (*SequentialActivityBEndpointSource, error) {" / `automationservice/internal/functions/activity/sequentialactivitybendpointsource.go:34` "type SequentialActivityBEndpointSourceDependencies struct{}" / `automationservice/internal/functions/activity/sequentialactivitybendpointsource.go:37` "return &SequentialActivityBEndpointSource{}, nil" — `subject:f8b98e0bbdd1 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/sequentialactivitybendpointsource.go:36` "func MakeSequentialActivityBEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *SequentialActivityBEndpointSourceDependencies) (*SequentialActivityBEndpointSource, error) {" / `automationservice/internal/app/makers.generated.go:284` "return activity.MakeSequentialActivityBEndpointSource(ctx, cfg, env, nil)" — `subject:f8b98e0bbdd1 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/internal/functions/activity/sequentialactivitybendpointsource.go:27` "sc.Collect(ctx, value)" — "Nothing described is missing: the received job enters the graph unchanged and the runtime returns the result; the stream ID is chosen on the sending side." — `subject:6544007e1f3a rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/internal/functions/activity/endpoint_lifecycle_test.go:33` "require.Equal(t, []string{\"canonical-job\"}, values)" — "endpoint_lifecycle_test.go: unchanged and current; checks that the job reaches the pipeline unchanged with the same context, and that a failed request adds nothing." — `subject:ff1f0d98a39d rule:0216d2d38799`
