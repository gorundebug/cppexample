# Review: ProcessWorkflowJob

| Field | Value |
|-------|-------|
| Task | `task-automation.ProcessWorkflowJob.md` |
| Subject | `automationservice/internal/functions/automation/processworkflowjob.go` |
| Identity | `automationservice/golang/automation/ProcessWorkflowJob/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/automation/processworkflowjob.go:32` "func MakeProcessWorkflowJob(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessWorkflowJobDependencies) (*ProcessWorkflowJob, error) {" / `automationservice/internal/functions/automation/processworkflowjob.go:27` "type ProcessWorkflowJobDependencies struct{}" / `automationservice/internal/functions/automation/processworkflowjob.go:33` "return &ProcessWorkflowJob{}, nil" — `subject:02658f9fb08a rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/automation/processworkflowjob.go:32` "func MakeProcessWorkflowJob(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessWorkflowJobDependencies) (*ProcessWorkflowJob, error) {" / `automationservice/internal/app/makers.generated.go:211` "return automation.MakeProcessWorkflowJob(ctx, cfg, env, nil)" — `subject:02658f9fb08a rule:dbc8eaff63e2`
