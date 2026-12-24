# Review: StandardAnalyticsSink

| Field | Value |
|-------|-------|
| Task | `task-endpoint.StandardAnalyticsSink.md` |
| Subject | `analyticsservice/internal/functions/endpoint/standard_analytics_sink.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/StandardAnalyticsSink/sink` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/standard_analytics_sink.hpp:53` "inline userver::engine::TaskWithResult<std::unique_ptr<StandardAnalyticsSink>> MakeStandardAnalyticsSink(" / `analyticsservice/internal/functions/endpoint/standard_analytics_sink.hpp:51` "struct StandardAnalyticsSinkDependencies {};" / `analyticsservice/internal/functions/endpoint/standard_analytics_sink.hpp:63` "return std::make_unique<StandardAnalyticsSink>();" — `subject:8b7ca7614bae rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/standard_analytics_sink.hpp:53` "inline userver::engine::TaskWithResult<std::unique_ptr<StandardAnalyticsSink>> MakeStandardAnalyticsSink(" / `analyticsservice/internal/app/makers.generated.cpp:265` "return functions::MakeStandardAnalyticsSink(std::move(context), config, environment, nullptr);" — `subject:8b7ca7614bae rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/endpoint/standard_analytics_sink.hpp:58` "return userver::utils::Async(" / `analyticsservice/internal/functions/endpoint/standard_analytics_sink.hpp:59` "\"make-standard_analytics_sink\", [context = std::move(context), &environment]() mutable {" — `subject:0be144aba4ea rule:4ae6812ec23a`
