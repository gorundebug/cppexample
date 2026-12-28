# Review: FanoutActivityCEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-activity.FanoutActivityCEndpointSource.md` |
| Subject | `automationservice/internal/functions/activity/fanoutactivitycendpointsource.go` |
| Identity | `automationservice/golang/activity/FanoutActivityCEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/fanoutactivitycendpointsource.go:36` "func MakeFanoutActivityCEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityCEndpointSourceDependencies) (*FanoutActivityCEndpointSource, error) {" / `automationservice/internal/functions/activity/fanoutactivitycendpointsource.go:34` "type FanoutActivityCEndpointSourceDependencies struct{}" / `automationservice/internal/functions/activity/fanoutactivitycendpointsource.go:37` "return &FanoutActivityCEndpointSource{}, nil" — `subject:a514aa1f097f rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/fanoutactivitycendpointsource.go:36` "func MakeFanoutActivityCEndpointSource(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *FanoutActivityCEndpointSourceDependencies) (*FanoutActivityCEndpointSource, error) {" / `automationservice/internal/app/makers.generated.go:244` "return activity.MakeFanoutActivityCEndpointSource(ctx, cfg, env, nil)" — `subject:a514aa1f097f rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/internal/functions/activity/fanoutactivitycendpointsource.go:27` "sc.Collect(ctx, value)" — "Nothing described is missing: the received job enters the graph unchanged and the runtime returns the result; the stream ID is chosen on the sending side." — `subject:49c4abf39338 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/internal/functions/activity/endpoint_lifecycle_test.go:33` "require.Equal(t, []string{\"canonical-job\"}, values)" — "endpoint_lifecycle_test.go: unchanged and current; checks that the job reaches the pipeline unchanged with the same context, and that a failed request adds nothing." — `subject:c7f64c21370c rule:0216d2d38799`
