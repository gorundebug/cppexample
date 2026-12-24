# Review: MultiJoinAnalyticsEvents

| Field | Value |
|-------|-------|
| Task | `task-multijoinanalytics.MultiJoinAnalyticsEvents.md` |
| Subject | `analyticsservice/internal/functions/multijoinanalytics/multi_join_analytics_events.hpp` |
| Identity | `analyticsservice/cppUserver/multijoinanalytics/MultiJoinAnalyticsEvents/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/multijoinanalytics/multi_join_analytics_events.hpp:53` "inline userver::engine::TaskWithResult<std::unique_ptr<MultiJoinAnalyticsEvents>> MakeMultiJoinAnalyticsEvents(" / `analyticsservice/internal/functions/multijoinanalytics/multi_join_analytics_events.hpp:51` "struct MultiJoinAnalyticsEventsDependencies {};" / `analyticsservice/internal/functions/multijoinanalytics/multi_join_analytics_events.hpp:63` "return std::make_unique<MultiJoinAnalyticsEvents>();" — `subject:65b899fc340b rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/multijoinanalytics/multi_join_analytics_events.hpp:53` "inline userver::engine::TaskWithResult<std::unique_ptr<MultiJoinAnalyticsEvents>> MakeMultiJoinAnalyticsEvents(" / `analyticsservice/internal/app/makers.generated.cpp:211` "return functions::MakeMultiJoinAnalyticsEvents(std::move(context), config, environment, nullptr);" — `subject:65b899fc340b rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/multijoinanalytics/multi_join_analytics_events.hpp:58` "return userver::utils::Async(" / `analyticsservice/internal/functions/multijoinanalytics/multi_join_analytics_events.hpp:59` "\"make-multi_join_analytics_events\", [context = std::move(context), &environment]() mutable {" — `subject:5c163282cb44 rule:4ae6812ec23a`
