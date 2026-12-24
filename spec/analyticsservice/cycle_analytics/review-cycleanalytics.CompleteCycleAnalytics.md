# Review: CompleteCycleAnalytics

| Field | Value |
|-------|-------|
| Task | `task-cycleanalytics.CompleteCycleAnalytics.md` |
| Subject | `analyticsservice/internal/functions/cycleanalytics/complete_cycle_analytics.hpp` |
| Identity | `analyticsservice/cppUserver/cycleanalytics/CompleteCycleAnalytics/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/cycleanalytics/complete_cycle_analytics.hpp:39` "inline userver::engine::TaskWithResult<std::unique_ptr<CompleteCycleAnalytics>> MakeCompleteCycleAnalytics(" / `analyticsservice/internal/functions/cycleanalytics/complete_cycle_analytics.hpp:37` "struct CompleteCycleAnalyticsDependencies {};" / `analyticsservice/internal/functions/cycleanalytics/complete_cycle_analytics.hpp:49` "return std::make_unique<CompleteCycleAnalytics>();" — `subject:8160efcbb6c7 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/cycleanalytics/complete_cycle_analytics.hpp:39` "inline userver::engine::TaskWithResult<std::unique_ptr<CompleteCycleAnalytics>> MakeCompleteCycleAnalytics(" / `analyticsservice/internal/app/makers.generated.cpp:103` "return functions::MakeCompleteCycleAnalytics(std::move(context), config, environment, nullptr);" — `subject:8160efcbb6c7 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/cycleanalytics/complete_cycle_analytics.hpp:44` "return userver::utils::Async(" / `analyticsservice/internal/functions/cycleanalytics/complete_cycle_analytics.hpp:45` "\"make-complete_cycle_analytics\", [context = std::move(context), &environment]() mutable {" — `subject:9a5103577759 rule:4ae6812ec23a`
