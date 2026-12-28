# Review: ProcessWorkflowJob

| Field | Value |
|-------|-------|
| Task | `task-automation.ProcessWorkflowJob.md` |
| Subject | `automationservice/internal/functions/automation/processworkflowjob.go` |
| Identity | `automationservice/golang/automation/ProcessWorkflowJob/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/automation/processworkflowjob.go:36` "func MakeProcessWorkflowJob(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessWorkflowJobDependencies) (*ProcessWorkflowJob, error) {" / `automationservice/internal/functions/automation/processworkflowjob.go:31` "type ProcessWorkflowJobDependencies struct{}" / `automationservice/internal/functions/automation/processworkflowjob.go:37` "return &ProcessWorkflowJob{}, nil" — `subject:338a3c50969e rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/automation/processworkflowjob.go:36` "func MakeProcessWorkflowJob(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessWorkflowJobDependencies) (*ProcessWorkflowJob, error) {" / `automationservice/internal/app/makers.generated.go:211` "return automation.MakeProcessWorkflowJob(ctx, cfg, env, nil)" — `subject:338a3c50969e rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/internal/functions/automation/processworkflowjob.go:25` "runtime.TemporalContinueAsNew(ctx, continuedPrefix+value)" / `automationservice/internal/functions/automation/processworkflowjob.go:27` "out.Out(ctx, \"workflow:processed:\"+strings.Replace(value, continuedPrefix, \"\", 1))" — "Nothing described is missing: one continuation with the prefix, then the result without it." — `subject:5f442e0606e3 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/internal/functions/automation/processworkflowjob_test.go:31` "require.Equal(t, \"continued:job-1\", request.NextInput)" — "processworkflowjob_test.go: unchanged and current; checks the single Continue-As-New request and the result without the continuation prefix." — `subject:2abb2c191c65 rule:0216d2d38799`
