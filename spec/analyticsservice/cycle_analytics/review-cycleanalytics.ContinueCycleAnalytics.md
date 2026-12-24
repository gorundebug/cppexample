# Review: ContinueCycleAnalytics

| Field | Value |
|-------|-------|
| Task | `task-cycleanalytics.ContinueCycleAnalytics.md` |
| Subject | `analyticsservice/internal/functions/cycleanalytics/continue_cycle_analytics.hpp` |
| Identity | `analyticsservice/cppUserver/cycleanalytics/ContinueCycleAnalytics/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/cycleanalytics/continue_cycle_analytics.hpp:39` "inline userver::engine::TaskWithResult<std::unique_ptr<ContinueCycleAnalytics>> MakeContinueCycleAnalytics(" / `analyticsservice/internal/functions/cycleanalytics/continue_cycle_analytics.hpp:37` "struct ContinueCycleAnalyticsDependencies {};" / `analyticsservice/internal/functions/cycleanalytics/continue_cycle_analytics.hpp:49` "return std::make_unique<ContinueCycleAnalytics>();" — `subject:c41fb1319692 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/cycleanalytics/continue_cycle_analytics.hpp:39` "inline userver::engine::TaskWithResult<std::unique_ptr<ContinueCycleAnalytics>> MakeContinueCycleAnalytics(" / `analyticsservice/internal/app/makers.generated.cpp:121` "return functions::MakeContinueCycleAnalytics(std::move(context), config, environment, nullptr);" — `subject:c41fb1319692 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/cycleanalytics/continue_cycle_analytics.hpp:44` "return userver::utils::Async(" / `analyticsservice/internal/functions/cycleanalytics/continue_cycle_analytics.hpp:45` "\"make-continue_cycle_analytics\", [context = std::move(context), &environment]() mutable {" — `subject:e585efb37833 rule:4ae6812ec23a`
