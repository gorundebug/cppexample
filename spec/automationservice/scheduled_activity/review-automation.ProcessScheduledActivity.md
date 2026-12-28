# Review: ProcessScheduledActivity

| Field | Value |
|-------|-------|
| Task | `task-automation.ProcessScheduledActivity.md` |
| Subject | `automationservice/internal/functions/automation/processscheduledactivity.go` |
| Identity | `automationservice/golang/automation/ProcessScheduledActivity/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/automation/processscheduledactivity.go:33` "func MakeProcessScheduledActivity(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessScheduledActivityDependencies) (*ProcessScheduledActivity, error) {" / `automationservice/internal/functions/automation/processscheduledactivity.go:28` "type ProcessScheduledActivityDependencies struct{}" / `automationservice/internal/functions/automation/processscheduledactivity.go:34` "return &ProcessScheduledActivity{}, nil" — `subject:4e3f1a516cad rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/automation/processscheduledactivity.go:33` "func MakeProcessScheduledActivity(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessScheduledActivityDependencies) (*ProcessScheduledActivity, error) {" / `automationservice/internal/app/makers.generated.go:147` "return automation.MakeProcessScheduledActivity(ctx, cfg, env, nil)" — `subject:4e3f1a516cad rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/internal/functions/automation/processscheduledactivity.go:23` "runtime.DurableCallHeartbeat(ctx, \"processing:\"+value)" / `automationservice/internal/functions/automation/processscheduledactivity.go:24` "out.Out(ctx, \"activity:processed:\"+value)" — "Nothing described is missing: the heartbeat value and the prefix are as described. Not mentioned: a failed heartbeat is reported by the runtime." — `subject:d5e1f9208897 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/internal/functions/automation/processscheduledactivity_test.go:27` "assert.Equal(t, []any{\"processing:scheduled-activity:schedule-1:trigger-1\"}, heartbeats)" — "processscheduledactivity_test.go: updated, current; the heartbeat of the scheduled Activity is now checked together with its result." — `subject:c94970fdebc4 rule:0216d2d38799`
