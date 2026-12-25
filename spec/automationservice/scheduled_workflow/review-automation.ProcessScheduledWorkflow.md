# Review: ProcessScheduledWorkflow

| Field | Value |
|-------|-------|
| Task | `task-automation.ProcessScheduledWorkflow.md` |
| Subject | `automationservice/internal/functions/automation/processscheduledworkflow.go` |
| Identity | `automationservice/golang/automation/ProcessScheduledWorkflow/operator` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/automation/processscheduledworkflow.go:27` "func MakeProcessScheduledWorkflow(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessScheduledWorkflowDependencies) (*ProcessScheduledWorkflow, error) {" / `automationservice/internal/functions/automation/processscheduledworkflow.go:22` "type ProcessScheduledWorkflowDependencies struct{}" / `automationservice/internal/functions/automation/processscheduledworkflow.go:28` "return &ProcessScheduledWorkflow{}, nil" — `subject:b0957979967e rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/automation/processscheduledworkflow.go:27` "func MakeProcessScheduledWorkflow(ctx context.Context, cfg *runtimecfg.MapStreamConfig, env environment.ServiceEnvironment, _ *ProcessScheduledWorkflowDependencies) (*ProcessScheduledWorkflow, error) {" / `automationservice/internal/app/makers.generated.go:163` "return automation.MakeProcessScheduledWorkflow(ctx, cfg, env, nil)" — `subject:b0957979967e rule:dbc8eaff63e2`
