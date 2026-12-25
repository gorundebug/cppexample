# Review: ScheduledActivityPause

| Field | Value |
|-------|-------|
| Task | `task-automation.ScheduledActivityPause.md` |
| Subject | `automationservice/internal/functions/automation/scheduledactivitypause.go` |
| Identity | `automationservice/golang/automation/ScheduledActivityPause/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/automation/scheduledactivitypause.go:34` "func MakeScheduledActivityPause(ctx context.Context, cfg *runtimecfg.DelayStreamConfig, env environment.ServiceEnvironment, _ *ScheduledActivityPauseDependencies) (*ScheduledActivityPause, error) {" / `automationservice/internal/functions/automation/scheduledactivitypause.go:30` "type ScheduledActivityPauseDependencies struct{}" / `automationservice/internal/functions/automation/scheduledactivitypause.go:55` "return f, nil" — `subject:2d07519d8780 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/automation/scheduledactivitypause.go:34` "func MakeScheduledActivityPause(ctx context.Context, cfg *runtimecfg.DelayStreamConfig, env environment.ServiceEnvironment, _ *ScheduledActivityPauseDependencies) (*ScheduledActivityPause, error) {" / `automationservice/internal/app/makers.generated.go:139` "return automation.MakeScheduledActivityPause(ctx, cfg, env, nil)" — `subject:2d07519d8780 rule:dbc8eaff63e2`
- [x] SA-CONFIG-002 — ok — `automationservice/internal/functions/automation/scheduledactivitypause.go:46` "Verify: func(snapshot *runtimecfg.RuntimeConfig) error { _, err := parseDuration(snapshot); return err }," / `automationservice/internal/functions/automation/scheduledactivitypause.go:52` "f.durationMillis.Store(duration)" — `subject:60a8efc1aa1f rule:ed0acfa3f233`
