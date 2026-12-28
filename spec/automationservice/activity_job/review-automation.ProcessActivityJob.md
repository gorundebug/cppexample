# Review: ProcessActivityJob

| Field | Value |
|-------|-------|
| Task | `task-automation.ProcessActivityJob.md` |
| Subject | `automationservice/internal/functions/automation/processactivityjob.go` |
| Identity | `automationservice/golang/automation/ProcessActivityJob/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/automation/processactivityjob.go:33` "func MakeProcessActivityJob(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessActivityJobDependencies) (*ProcessActivityJob, error) {" / `automationservice/internal/functions/automation/processactivityjob.go:28` "type ProcessActivityJobDependencies struct{}" / `automationservice/internal/functions/automation/processactivityjob.go:34` "return &ProcessActivityJob{}, nil" — `subject:34cf39ac15dd rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/automation/processactivityjob.go:33` "func MakeProcessActivityJob(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessActivityJobDependencies) (*ProcessActivityJob, error) {" / `automationservice/internal/app/makers.generated.go:91` "return automation.MakeProcessActivityJob(ctx, cfg, env, nil)" — `subject:34cf39ac15dd rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/internal/functions/automation/processactivityjob.go:23` "runtime.DurableCallHeartbeat(ctx, \"processing:\"+value)" / `automationservice/internal/functions/automation/processactivityjob.go:24` "out.Out(ctx, \"activity:processed:\"+value)" — "Nothing described is missing: the heartbeat value and the prefix are as described. Not mentioned: a failed heartbeat is reported by the runtime." — `subject:768c805f46c3 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/internal/functions/automation/processactivityjob_test.go:29` "require.Equal(t, []any{\"processing:job-1\"}, heartbeats)" — "processactivityjob_test.go: unchanged and current; checks the recorded heartbeat and the visible result." — `subject:a7851782839c rule:0216d2d38799`
