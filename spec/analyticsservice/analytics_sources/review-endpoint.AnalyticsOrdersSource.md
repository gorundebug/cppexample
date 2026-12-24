# Review: AnalyticsOrdersSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.AnalyticsOrdersSource.md` |
| Subject | `analyticsservice/internal/functions/endpoint/analytics_orders_source.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/AnalyticsOrdersSource/source` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/analytics_orders_source.hpp:69` "inline userver::engine::TaskWithResult<std::unique_ptr<AnalyticsOrdersSource>> MakeAnalyticsOrdersSource(" / `analyticsservice/internal/functions/endpoint/analytics_orders_source.hpp:67` "struct AnalyticsOrdersSourceDependencies {};" / `analyticsservice/internal/functions/endpoint/analytics_orders_source.hpp:79` "return std::make_unique<AnalyticsOrdersSource>();" — `subject:fca6255103a9 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/analytics_orders_source.hpp:69` "inline userver::engine::TaskWithResult<std::unique_ptr<AnalyticsOrdersSource>> MakeAnalyticsOrdersSource(" / `analyticsservice/internal/app/makers.generated.cpp:58` "return functions::MakeAnalyticsOrdersSource(std::move(context), config, environment, nullptr);" — `subject:fca6255103a9 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/endpoint/analytics_orders_source.hpp:74` "return userver::utils::Async(" / `analyticsservice/internal/functions/endpoint/analytics_orders_source.hpp:75` "\"make-analytics_orders_source\", [context = std::move(context), &environment]() mutable {" — `subject:e882716c7dd1 rule:4ae6812ec23a`
