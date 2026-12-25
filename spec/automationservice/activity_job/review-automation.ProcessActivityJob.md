# Review: ProcessActivityJob

| Field | Value |
|-------|-------|
| Task | `task-automation.ProcessActivityJob.md` |
| Subject | `automationservice/internal/functions/automation/processactivityjob.go` |
| Identity | `automationservice/golang/automation/ProcessActivityJob/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/automation/processactivityjob.go:28` "func MakeProcessActivityJob(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessActivityJobDependencies) (*ProcessActivityJob, error) {" / `automationservice/internal/functions/automation/processactivityjob.go:23` "type ProcessActivityJobDependencies struct{}" / `automationservice/internal/functions/automation/processactivityjob.go:29` "return &ProcessActivityJob{}, nil" — `subject:aa90df3ceeb2 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/automation/processactivityjob.go:28` "func MakeProcessActivityJob(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessActivityJobDependencies) (*ProcessActivityJob, error) {" / `automationservice/internal/app/makers.generated.go:91` "return automation.MakeProcessActivityJob(ctx, cfg, env, nil)" — `subject:aa90df3ceeb2 rule:dbc8eaff63e2`
