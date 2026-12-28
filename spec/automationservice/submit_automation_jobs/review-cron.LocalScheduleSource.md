# Review: LocalScheduleSource

| Field | Value |
|-------|-------|
| Task | `task-cron.LocalScheduleSource.md` |
| Subject | `automationservice/internal/functions/cron/localschedulesource.go` |
| Identity | `automationservice/golang/cron/LocalScheduleSource/source` |

- [x] SA-MAKER-003 — ok — `automationservice/internal/functions/cron/localschedulesource.go:69` "func MakeLocalScheduleSource(" / `automationservice/internal/functions/cron/localschedulesource.go:66` "type LocalScheduleSourceDependencies struct{}" / `automationservice/internal/functions/cron/localschedulesource.go:74` "return &LocalScheduleSource{}, nil" — `subject:613cae71290b rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `automationservice/internal/functions/cron/localschedulesource.go:69` "func MakeLocalScheduleSource(" / `automationservice/internal/app/makers.generated.go:292` "return cron.MakeLocalScheduleSource(ctx, cfg, env, nil)" — `subject:613cae71290b rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `automationservice/internal/functions/cron/localschedulesource.go:51` "fmt.Sprintf(\"local:%s:%s\", trigger.ScheduleID, trigger.TriggerID)" — "Nothing described is missing: the word local, the schedule ID and the trigger ID are joined by colons." — `subject:52ea180e9d9c rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `automationservice/internal/functions/cron/localschedulesource_test.go:34` "assert.Equal(t, []string{\"local:local-cleanup:trigger-1\"}, collected)" — "localschedulesource_test.go: unchanged and current; checks the exact value built from the schedule and trigger IDs; only the description changed." — `subject:50624db86977 rule:0216d2d38799`
