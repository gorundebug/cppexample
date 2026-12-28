# Review: AnalyticsScheduleSource

| Field | Value |
|-------|-------|
| Task | `task-cron.AnalyticsScheduleSource.md` |
| Subject | `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp` |
| Identity | `analyticsservice/cppUserver/cron/AnalyticsScheduleSource/source` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp:39` "struct AnalyticsScheduleSourceDependencies {};" / `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp:55` "return std::make_unique<AnalyticsScheduleSource>();" / `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp:42` "MakeAnalyticsScheduleSource(" — `subject:2388dfd7dcb7 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp:42` "MakeAnalyticsScheduleSource(" / `analyticsservice/internal/app/makers.generated.cpp:102` "MakeAnalyticsScheduleSource(" — `subject:2388dfd7dcb7 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp:32` "\"analytics:\" + trigger.scheduleId + \":\" + trigger.triggerId" — "Nothing described is missing: the three parts are joined by colons." — `subject:208c4d431a96 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/internal/functions/cron/analytics_schedule_source_test.cpp:25` "EXPECT_EQ(stream.values," — "analytics_schedule_source_test.cpp: unchanged and current; checks the exact message." — `subject:ce8c1bfae41c rule:0216d2d38799`
