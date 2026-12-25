# Review: CycleAnalyticsInputSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.CycleAnalyticsInputSource.md` |
| Subject | `analyticsservice/internal/functions/endpoint/cycle_analytics_input_source.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/CycleAnalyticsInputSource/source` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/cycle_analytics_input_source.hpp:67` "inline userver::engine::TaskWithResult<std::unique_ptr<CycleAnalyticsInputSource>> MakeCycleAnalyticsInputSource(" / `analyticsservice/internal/functions/endpoint/cycle_analytics_input_source.hpp:65` "struct CycleAnalyticsInputSourceDependencies {};" / `analyticsservice/internal/functions/endpoint/cycle_analytics_input_source.hpp:77` "return std::make_unique<CycleAnalyticsInputSource>();" — `subject:c6c98a50682c rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/cycle_analytics_input_source.hpp:67` "inline userver::engine::TaskWithResult<std::unique_ptr<CycleAnalyticsInputSource>> MakeCycleAnalyticsInputSource(" / `analyticsservice/internal/app/makers.generated.cpp:139` "return functions::MakeCycleAnalyticsInputSource(std::move(context), config, environment, nullptr);" — `subject:c6c98a50682c rule:dbc8eaff63e2`
