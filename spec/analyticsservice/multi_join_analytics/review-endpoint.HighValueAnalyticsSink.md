# Review: HighValueAnalyticsSink

| Field | Value |
|-------|-------|
| Task | `task-endpoint.HighValueAnalyticsSink.md` |
| Subject | `analyticsservice/internal/functions/endpoint/high_value_analytics_sink.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/HighValueAnalyticsSink/sink` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/high_value_analytics_sink.hpp:53` "inline userver::engine::TaskWithResult<std::unique_ptr<HighValueAnalyticsSink>> MakeHighValueAnalyticsSink(" / `analyticsservice/internal/functions/endpoint/high_value_analytics_sink.hpp:51` "struct HighValueAnalyticsSinkDependencies {};" / `analyticsservice/internal/functions/endpoint/high_value_analytics_sink.hpp:63` "return std::make_unique<HighValueAnalyticsSink>();" — `subject:057755a2dbc2 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/high_value_analytics_sink.hpp:53` "inline userver::engine::TaskWithResult<std::unique_ptr<HighValueAnalyticsSink>> MakeHighValueAnalyticsSink(" / `analyticsservice/internal/app/makers.generated.cpp:247` "return functions::MakeHighValueAnalyticsSink(std::move(context), config, environment, nullptr);" — `subject:057755a2dbc2 rule:dbc8eaff63e2`
