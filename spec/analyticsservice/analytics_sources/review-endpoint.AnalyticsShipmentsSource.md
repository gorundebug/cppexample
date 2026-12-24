# Review: AnalyticsShipmentsSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.AnalyticsShipmentsSource.md` |
| Subject | `analyticsservice/internal/functions/endpoint/analytics_shipments_source.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/AnalyticsShipmentsSource/source` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/analytics_shipments_source.hpp:69` "inline userver::engine::TaskWithResult<std::unique_ptr<AnalyticsShipmentsSource>> MakeAnalyticsShipmentsSource(" / `analyticsservice/internal/functions/endpoint/analytics_shipments_source.hpp:67` "struct AnalyticsShipmentsSourceDependencies {};" / `analyticsservice/internal/functions/endpoint/analytics_shipments_source.hpp:79` "return std::make_unique<AnalyticsShipmentsSource>();" — `subject:b0f28ae83265 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/analytics_shipments_source.hpp:69` "inline userver::engine::TaskWithResult<std::unique_ptr<AnalyticsShipmentsSource>> MakeAnalyticsShipmentsSource(" / `analyticsservice/internal/app/makers.generated.cpp:85` "return functions::MakeAnalyticsShipmentsSource(std::move(context), config, environment, nullptr);" — `subject:b0f28ae83265 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/endpoint/analytics_shipments_source.hpp:74` "return userver::utils::Async(" / `analyticsservice/internal/functions/endpoint/analytics_shipments_source.hpp:75` "\"make-analytics_shipments_source\", [context = std::move(context), &environment]() mutable {" — `subject:3b1c26bba142 rule:4ae6812ec23a`
