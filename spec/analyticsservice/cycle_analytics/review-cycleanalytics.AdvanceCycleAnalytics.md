# Review: AdvanceCycleAnalytics

| Field | Value |
|-------|-------|
| Task | `task-cycleanalytics.AdvanceCycleAnalytics.md` |
| Subject | `analyticsservice/internal/functions/cycleanalytics/advance_cycle_analytics.hpp` |
| Identity | `analyticsservice/cppUserver/cycleanalytics/AdvanceCycleAnalytics/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/cycleanalytics/advance_cycle_analytics.hpp:42` "inline userver::engine::TaskWithResult<std::unique_ptr<AdvanceCycleAnalytics>> MakeAdvanceCycleAnalytics(" / `analyticsservice/internal/functions/cycleanalytics/advance_cycle_analytics.hpp:40` "struct AdvanceCycleAnalyticsDependencies {};" / `analyticsservice/internal/functions/cycleanalytics/advance_cycle_analytics.hpp:52` "return std::make_unique<AdvanceCycleAnalytics>();" — `subject:d92630cab16b rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/cycleanalytics/advance_cycle_analytics.hpp:42` "inline userver::engine::TaskWithResult<std::unique_ptr<AdvanceCycleAnalytics>> MakeAdvanceCycleAnalytics(" / `analyticsservice/internal/app/makers.generated.cpp:49` "return functions::MakeAdvanceCycleAnalytics(std::move(context), config, environment, nullptr);" — `subject:d92630cab16b rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/cycleanalytics/advance_cycle_analytics.hpp:47` "return userver::utils::Async(" / `analyticsservice/internal/functions/cycleanalytics/advance_cycle_analytics.hpp:48` "\"make-advance_cycle_analytics\", [context = std::move(context), &environment]() mutable {" — `subject:a5fbc07d4ec8 rule:4ae6812ec23a`
