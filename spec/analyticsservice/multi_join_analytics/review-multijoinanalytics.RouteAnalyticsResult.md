# Review: RouteAnalyticsResult

| Field | Value |
|-------|-------|
| Task | `task-multijoinanalytics.RouteAnalyticsResult.md` |
| Subject | `analyticsservice/internal/functions/multijoinanalytics/route_analytics_result.hpp` |
| Identity | `analyticsservice/cppUserver/multijoinanalytics/RouteAnalyticsResult/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/multijoinanalytics/route_analytics_result.hpp:38` "inline userver::engine::TaskWithResult<std::unique_ptr<RouteAnalyticsResult>> MakeRouteAnalyticsResult(" / `analyticsservice/internal/functions/multijoinanalytics/route_analytics_result.hpp:36` "struct RouteAnalyticsResultDependencies {};" / `analyticsservice/internal/functions/multijoinanalytics/route_analytics_result.hpp:48` "return std::make_unique<RouteAnalyticsResult>();" — `subject:0e003e766bd7 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/multijoinanalytics/route_analytics_result.hpp:38` "inline userver::engine::TaskWithResult<std::unique_ptr<RouteAnalyticsResult>> MakeRouteAnalyticsResult(" / `analyticsservice/internal/app/makers.generated.cpp:220` "return functions::MakeRouteAnalyticsResult(std::move(context), config, environment, nullptr);" — `subject:0e003e766bd7 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/multijoinanalytics/route_analytics_result.hpp:43` "return userver::utils::Async(" / `analyticsservice/internal/functions/multijoinanalytics/route_analytics_result.hpp:44` "\"make-route_analytics_result\", [context = std::move(context), &environment]() mutable {" — `subject:0c10d9861b1a rule:4ae6812ec23a`
