# Review: ProcessScheduledWorkflow

| Field | Value |
|-------|-------|
| Task | `task-automation.ProcessScheduledWorkflow.md` |
| Subject | `automationservice/internal/functions/automation/processscheduledworkflow.go` |
| Identity | `automationservice/golang/automation/ProcessScheduledWorkflow/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/automation/processscheduledworkflow.go:26` "func MakeProcessScheduledWorkflow(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessScheduledWorkflowDependencies) (*ProcessScheduledWorkflow, error) {" / `automationservice/internal/functions/automation/processscheduledworkflow.go:24` "type ProcessScheduledWorkflowDependencies struct{}" / `automationservice/internal/functions/automation/processscheduledworkflow.go:27` "return &ProcessScheduledWorkflow{}, nil" — `subject:015b110fb9f1 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/automation/processscheduledworkflow.go:26` "func MakeProcessScheduledWorkflow(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessScheduledWorkflowDependencies) (*ProcessScheduledWorkflow, error) {" / `automationservice/internal/app/makers.generated.go:163` "return automation.MakeProcessScheduledWorkflow(ctx, cfg, env, nil)" — `subject:015b110fb9f1 rule:dbc8eaff63e2`
