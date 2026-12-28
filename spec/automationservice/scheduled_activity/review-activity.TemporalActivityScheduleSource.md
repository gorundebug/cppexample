# Review: TemporalActivityScheduleSource

| Field | Value |
|-------|-------|
| Task | `task-activity.TemporalActivityScheduleSource.md` |
| Subject | `automationservice/internal/functions/activity/temporalactivityschedulesource.go` |
| Identity | `automationservice/golang/activity/TemporalActivityScheduleSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/activity/temporalactivityschedulesource.go:72` "func MakeTemporalActivityScheduleSource(" / `automationservice/internal/functions/activity/temporalactivityschedulesource.go:69` "type TemporalActivityScheduleSourceDependencies struct{}" / `automationservice/internal/functions/activity/temporalactivityschedulesource.go:77` "return &TemporalActivityScheduleSource{}, nil" — `subject:d2e6662bd9d4 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/activity/temporalactivityschedulesource.go:72` "func MakeTemporalActivityScheduleSource(" / `automationservice/internal/app/makers.generated.go:260` "return activity.MakeTemporalActivityScheduleSource(ctx, cfg, env, nil)" — `subject:d2e6662bd9d4 rule:dbc8eaff63e2`
- [x] SA-ERROR-002 — ok — `automationservice/internal/functions/activity/temporalactivityschedulesource.go:52` "return fmt.Errorf(\"send heartbeat of scheduled activity %s: %w\", trigger.TriggerID, err)" — `subject:f65ff100efe6 rule:c3948681de40`
- [x] SA-TASK-006 — ok — `automationservice/internal/functions/activity/temporalactivityschedulesource.go:54` "fmt.Sprintf(\"scheduled-activity:%s:%s\", trigger.ScheduleID, trigger.TriggerID)" / `automationservice/internal/functions/activity/temporalactivityschedulesource.go:51` "runtime.DurableCallHeartbeat(ctx, \"scheduled:\"+trigger.TriggerID)" — "Nothing described is missing: the heartbeat and the three parts of the message match. Not mentioned: a failed heartbeat stops the job with its cause." — `subject:6b2101f43f48 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/internal/functions/activity/temporalactivityschedulesource_test.go:52` "require.ErrorIs(t, err, failure)" — "temporalactivityschedulesource_test.go: updated, current; the heartbeat of the firing is now checked, and a new case checks that a failed heartbeat keeps its cause and creates no job; the value built from the schedule and trigger IDs stays valid." — `subject:6429d2656306 rule:0216d2d38799`
