# Review: AnalyticsScheduleSource

| Field | Value |
|-------|-------|
| Task | `task-cron.AnalyticsScheduleSource.md` |
| Subject | `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp` |
| Identity | `analyticsservice/cppUserver/cron/AnalyticsScheduleSource/source` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp:41` "inline userver::engine::TaskWithResult<std::unique_ptr<AnalyticsScheduleSource>> MakeAnalyticsScheduleSource(" / `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp:39` "struct AnalyticsScheduleSourceDependencies {};" / `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp:51` "return std::make_unique<AnalyticsScheduleSource>();" — `subject:4b8dd60a501d rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp:41` "inline userver::engine::TaskWithResult<std::unique_ptr<AnalyticsScheduleSource>> MakeAnalyticsScheduleSource(" / `analyticsservice/internal/app/makers.generated.cpp:76` "return functions::MakeAnalyticsScheduleSource(std::move(context), config, environment, nullptr);" — `subject:4b8dd60a501d rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp:46` "return userver::utils::Async(" / `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp:47` "\"maker-MakeAnalyticsScheduleSource\", [context = std::move(context), &environment]() mutable {" — `subject:62496e407223 rule:4ae6812ec23a`
