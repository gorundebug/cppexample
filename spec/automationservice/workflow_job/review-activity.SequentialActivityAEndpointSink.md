# Review: SequentialActivityAEndpointSink

| Field | Value |
|-------|-------|
| Task | `task-activity.SequentialActivityAEndpointSink.md` |
| Subject | `automationservice/internal/functions/activity/sequentialactivityaendpointsink.go` |
| Identity | `automationservice/golang/activity/SequentialActivityAEndpointSink/sink` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/sequentialactivityaendpointsink.go:36` "func MakeSequentialActivityAEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *SequentialActivityAEndpointSinkDependencies) (*SequentialActivityAEndpointSink, error) {" / `automationservice/internal/functions/activity/sequentialactivityaendpointsink.go:34` "type SequentialActivityAEndpointSinkDependencies struct{}" / `automationservice/internal/functions/activity/sequentialactivityaendpointsink.go:37` "return &SequentialActivityAEndpointSink{}, nil" — `subject:0a135ebc3ba9 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/sequentialactivityaendpointsink.go:36` "func MakeSequentialActivityAEndpointSink(_ context.Context, _ *runtimecfg.TemporalEndpointConfig, _ environment.ServiceEnvironment, _ *SequentialActivityAEndpointSinkDependencies) (*SequentialActivityAEndpointSink, error) {" / `automationservice/internal/app/makers.generated.go:357` "return activity.MakeSequentialActivityAEndpointSink(ctx, cfg, env, nil)" — `subject:0a135ebc3ba9 rule:dbc8eaff63e2`
