# Review: ProcessScheduledActivity

| Field | Value |
|-------|-------|
| Task | `task-automation.ProcessScheduledActivity.md` |
| Subject | `automationservice/internal/functions/automation/processscheduledactivity.go` |
| Identity | `automationservice/golang/automation/ProcessScheduledActivity/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/automation/processscheduledactivity.go:27` "func MakeProcessScheduledActivity(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessScheduledActivityDependencies) (*ProcessScheduledActivity, error) {" / `automationservice/internal/functions/automation/processscheduledactivity.go:25` "type ProcessScheduledActivityDependencies struct{}" / `automationservice/internal/functions/automation/processscheduledactivity.go:28` "return &ProcessScheduledActivity{}, nil" — `subject:7aefbb9db67e rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/automation/processscheduledactivity.go:27` "func MakeProcessScheduledActivity(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessScheduledActivityDependencies) (*ProcessScheduledActivity, error) {" / `automationservice/internal/app/makers.generated.go:147` "return automation.MakeProcessScheduledActivity(ctx, cfg, env, nil)" — `subject:7aefbb9db67e rule:dbc8eaff63e2`
