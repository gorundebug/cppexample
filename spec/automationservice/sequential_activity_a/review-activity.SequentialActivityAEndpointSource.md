# Review: SequentialActivityAEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-activity.SequentialActivityAEndpointSource.md` |
| Subject | `automationservice/internal/functions/activity/sequentialactivityaendpointsource.go` |
| Identity | `automationservice/golang/activity/SequentialActivityAEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/sequentialactivityaendpointsource.go:36` "func MakeSequentialActivityAEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *SequentialActivityAEndpointSourceDependencies) (*SequentialActivityAEndpointSource, error) {" / `automationservice/internal/functions/activity/sequentialactivityaendpointsource.go:34` "type SequentialActivityAEndpointSourceDependencies struct{}" / `automationservice/internal/functions/activity/sequentialactivityaendpointsource.go:37` "return &SequentialActivityAEndpointSource{}, nil" — `subject:04696495b1e1 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/sequentialactivityaendpointsource.go:36` "func MakeSequentialActivityAEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *SequentialActivityAEndpointSourceDependencies) (*SequentialActivityAEndpointSource, error) {" / `automationservice/internal/app/makers.generated.go:276` "return activity.MakeSequentialActivityAEndpointSource(ctx, cfg, env, nil)" — `subject:04696495b1e1 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/internal/functions/activity/sequentialactivityaendpointsource.go:27` "sc.Collect(ctx, value)" — "Nothing described is missing: the received job enters the graph unchanged and the runtime returns the result; the stream ID is chosen on the sending side." — `subject:0a059dbf5f7d rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/internal/functions/activity/endpoint_lifecycle_test.go:33` "require.Equal(t, []string{\"canonical-job\"}, values)" — "endpoint_lifecycle_test.go: unchanged and current; checks that the job reaches the pipeline unchanged with the same context, and that a failed request adds nothing." — `subject:418acd5f897b rule:0216d2d38799`
