# Review: FanoutActivityBEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-activity.FanoutActivityBEndpointSource.md` |
| Subject | `automationservice/internal/functions/activity/fanoutactivitybendpointsource.go` |
| Identity | `automationservice/golang/activity/FanoutActivityBEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/fanoutactivitybendpointsource.go:36` "func MakeFanoutActivityBEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityBEndpointSourceDependencies) (*FanoutActivityBEndpointSource, error) {" / `automationservice/internal/functions/activity/fanoutactivitybendpointsource.go:34` "type FanoutActivityBEndpointSourceDependencies struct{}" / `automationservice/internal/functions/activity/fanoutactivitybendpointsource.go:37` "return &FanoutActivityBEndpointSource{}, nil" — `subject:64b34a2233d4 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/fanoutactivitybendpointsource.go:36` "func MakeFanoutActivityBEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityBEndpointSourceDependencies) (*FanoutActivityBEndpointSource, error) {" / `automationservice/internal/app/makers.generated.go:236` "return activity.MakeFanoutActivityBEndpointSource(ctx, cfg, env, nil)" — `subject:64b34a2233d4 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/internal/functions/activity/fanoutactivitybendpointsource.go:27` "sc.Collect(ctx, value)" — "Nothing described is missing: the received job enters the graph unchanged and the runtime returns the result; the stream ID is chosen on the sending side." — `subject:3e66b2404b11 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/internal/functions/activity/endpoint_lifecycle_test.go:33` "require.Equal(t, []string{\"canonical-job\"}, values)" — "endpoint_lifecycle_test.go: unchanged and current; checks that the job reaches the pipeline unchanged with the same context, and that a failed request adds nothing." — `subject:e05f8dfafb3e rule:0216d2d38799`
