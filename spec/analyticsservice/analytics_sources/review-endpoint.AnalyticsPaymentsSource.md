# Review: AnalyticsPaymentsSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.AnalyticsPaymentsSource.md` |
| Subject | `analyticsservice/internal/functions/endpoint/analytics_payments_source.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/AnalyticsPaymentsSource/source` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/analytics_payments_source.hpp:69` "inline userver::engine::TaskWithResult<std::unique_ptr<AnalyticsPaymentsSource>> MakeAnalyticsPaymentsSource(" / `analyticsservice/internal/functions/endpoint/analytics_payments_source.hpp:67` "struct AnalyticsPaymentsSourceDependencies {};" / `analyticsservice/internal/functions/endpoint/analytics_payments_source.hpp:79` "return std::make_unique<AnalyticsPaymentsSource>();" — `subject:00f67a6b1bb2 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/analytics_payments_source.hpp:69` "inline userver::engine::TaskWithResult<std::unique_ptr<AnalyticsPaymentsSource>> MakeAnalyticsPaymentsSource(" / `analyticsservice/internal/app/makers.generated.cpp:67` "return functions::MakeAnalyticsPaymentsSource(std::move(context), config, environment, nullptr);" — `subject:00f67a6b1bb2 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/endpoint/analytics_payments_source.hpp:74` "return userver::utils::Async(" / `analyticsservice/internal/functions/endpoint/analytics_payments_source.hpp:75` "\"make-analytics_payments_source\", [context = std::move(context), &environment]() mutable {" — `subject:ebbca8384b0e rule:4ae6812ec23a`
