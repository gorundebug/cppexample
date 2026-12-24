# Review: ProcessWorkflowJob

| Field | Value |
|-------|-------|
| Task | `task-automation.ProcessWorkflowJob.md` |
| Subject | `automationservice/internal/functions/automation/processworkflowjob.go` |
| Identity | `automationservice/golang/automation/ProcessWorkflowJob/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/automation/processworkflowjob.go:31` "func MakeProcessWorkflowJob(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessWorkflowJobDependencies) (*ProcessWorkflowJob, error) {" / `automationservice/internal/functions/automation/processworkflowjob.go:29` "type ProcessWorkflowJobDependencies struct{}" / `automationservice/internal/functions/automation/processworkflowjob.go:32` "return &ProcessWorkflowJob{}, nil" — `subject:1953c954f682 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/automation/processworkflowjob.go:31` "func MakeProcessWorkflowJob(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessWorkflowJobDependencies) (*ProcessWorkflowJob, error) {" / `automationservice/internal/app/makers.generated.go:211` "return automation.MakeProcessWorkflowJob(ctx, cfg, env, nil)" — `subject:1953c954f682 rule:dbc8eaff63e2`
