# Review: ScheduledWorkflowPause

| Field | Value |
|-------|-------|
| Task | `task-automation.ScheduledWorkflowPause.md` |
| Subject | `automationservice/internal/functions/automation/scheduledworkflowpause.go` |
| Identity | `automationservice/golang/automation/ScheduledWorkflowPause/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/automation/scheduledworkflowpause.go:34` "func MakeScheduledWorkflowPause(ctx context.Context, cfg *runtimecfg.DelayStreamConfig, env environment.ServiceEnvironment, _ *ScheduledWorkflowPauseDependencies) (*ScheduledWorkflowPause, error) {" / `automationservice/internal/functions/automation/scheduledworkflowpause.go:30` "type ScheduledWorkflowPauseDependencies struct{}" / `automationservice/internal/functions/automation/scheduledworkflowpause.go:55` "return f, nil" — `subject:930f18d509dc rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/automation/scheduledworkflowpause.go:34` "func MakeScheduledWorkflowPause(ctx context.Context, cfg *runtimecfg.DelayStreamConfig, env environment.ServiceEnvironment, _ *ScheduledWorkflowPauseDependencies) (*ScheduledWorkflowPause, error) {" / `automationservice/internal/app/makers.generated.go:155` "return automation.MakeScheduledWorkflowPause(ctx, cfg, env, nil)" — `subject:930f18d509dc rule:dbc8eaff63e2`
- [x] SA-CONFIG-002 — ok — `automationservice/internal/functions/automation/scheduledworkflowpause.go:46` "Verify: func(snapshot *runtimecfg.RuntimeConfig) error { _, err := parseDuration(snapshot); return err }," / `automationservice/internal/functions/automation/scheduledworkflowpause.go:52` "f.durationMillis.Store(duration)" — `subject:007bb3d6cf20 rule:ed0acfa3f233`
