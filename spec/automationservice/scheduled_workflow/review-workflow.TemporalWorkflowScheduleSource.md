# Review: TemporalWorkflowScheduleSource

| Field | Value |
|-------|-------|
| Task | `task-workflow.TemporalWorkflowScheduleSource.md` |
| Subject | `automationservice/internal/functions/workflow/temporalworkflowschedulesource.go` |
| Identity | `automationservice/golang/workflow/TemporalWorkflowScheduleSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/workflow/temporalworkflowschedulesource.go:69` "func MakeTemporalWorkflowScheduleSource(" / `automationservice/internal/functions/workflow/temporalworkflowschedulesource.go:66` "type TemporalWorkflowScheduleSourceDependencies struct{}" / `automationservice/internal/functions/workflow/temporalworkflowschedulesource.go:74` "return &TemporalWorkflowScheduleSource{}, nil" — `subject:f39cf12715c4 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/workflow/temporalworkflowschedulesource.go:69` "func MakeTemporalWorkflowScheduleSource(" / `automationservice/internal/app/makers.generated.go:268` "return workflow.MakeTemporalWorkflowScheduleSource(ctx, cfg, env, nil)" — `subject:f39cf12715c4 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/internal/functions/workflow/temporalworkflowschedulesource.go:51` "fmt.Sprintf(\"scheduled-workflow:%s:%s\", trigger.ScheduleID, trigger.TriggerID)" — "Nothing described is missing: the three parts are joined by colons." — `subject:ae2ec0ee381c rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/internal/functions/workflow/temporalworkflowschedulesource_test.go:34` "require.Equal(t, []string{\"scheduled-workflow:workflow-schedule:trigger-2\"}, collected)" — "temporalworkflowschedulesource_test.go: unchanged and current; checks the exact value built from the schedule and trigger IDs; only the description changed." — `subject:682f62341582 rule:0216d2d38799`
