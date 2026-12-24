# Review: CycleAnalyticsResultSink

| Field | Value |
|-------|-------|
| Task | `task-endpoint.CycleAnalyticsResultSink.md` |
| Subject | `analyticsservice/internal/functions/endpoint/cycle_analytics_result_sink.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/CycleAnalyticsResultSink/sink` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/cycle_analytics_result_sink.hpp:52` "inline userver::engine::TaskWithResult<std::unique_ptr<CycleAnalyticsResultSink>> MakeCycleAnalyticsResultSink(" / `analyticsservice/internal/functions/endpoint/cycle_analytics_result_sink.hpp:50` "struct CycleAnalyticsResultSinkDependencies {};" / `analyticsservice/internal/functions/endpoint/cycle_analytics_result_sink.hpp:62` "return std::make_unique<CycleAnalyticsResultSink>();" — `subject:1eadf485b2a6 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/cycle_analytics_result_sink.hpp:52` "inline userver::engine::TaskWithResult<std::unique_ptr<CycleAnalyticsResultSink>> MakeCycleAnalyticsResultSink(" / `analyticsservice/internal/app/makers.generated.cpp:238` "return functions::MakeCycleAnalyticsResultSink(std::move(context), config, environment, nullptr);" — `subject:1eadf485b2a6 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/endpoint/cycle_analytics_result_sink.hpp:57` "return userver::utils::Async(" / `analyticsservice/internal/functions/endpoint/cycle_analytics_result_sink.hpp:58` "\"make-cycle_analytics_result_sink\", [context = std::move(context), &environment]() mutable {" — `subject:ac2e2c178ece rule:4ae6812ec23a`
