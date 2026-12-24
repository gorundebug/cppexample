# Review: ScheduledWorkflowPause

| Field | Value |
|-------|-------|
| Task | `task-automation.ScheduledWorkflowPause.md` |
| Subject | `automationservice/internal/functions/automation/scheduledworkflowpause.go` |
| Identity | `automationservice/golang/automation/ScheduledWorkflowPause/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/automation/scheduledworkflowpause.go:33` "func MakeScheduledWorkflowPause(ctx context.Context, cfg *runtimecfg.DelayStreamConfig, env environment.ServiceEnvironment, _ *ScheduledWorkflowPauseDependencies) (*ScheduledWorkflowPause, error) {" / `automationservice/internal/functions/automation/scheduledworkflowpause.go:31` "type ScheduledWorkflowPauseDependencies struct{}" / `automationservice/internal/functions/automation/scheduledworkflowpause.go:54` "return f, nil" — `subject:2fbca94923f2 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/automation/scheduledworkflowpause.go:33` "func MakeScheduledWorkflowPause(ctx context.Context, cfg *runtimecfg.DelayStreamConfig, env environment.ServiceEnvironment, _ *ScheduledWorkflowPauseDependencies) (*ScheduledWorkflowPause, error) {" / `automationservice/internal/app/makers.generated.go:155` "return automation.MakeScheduledWorkflowPause(ctx, cfg, env, nil)" — `subject:2fbca94923f2 rule:dbc8eaff63e2`
- [x] SA-CONFIG-002 — ok — `automationservice/internal/functions/automation/scheduledworkflowpause.go:45` "Verify: func(snapshot *runtimecfg.RuntimeConfig) error { _, err := parseDuration(snapshot); return err }," / `automationservice/internal/functions/automation/scheduledworkflowpause.go:51` "f.durationMillis.Store(duration)" — `subject:25668b758c58 rule:ed0acfa3f233`
