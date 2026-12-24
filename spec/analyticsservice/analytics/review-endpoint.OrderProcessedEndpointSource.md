# Review: OrderProcessedEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.OrderProcessedEndpointSource.md` |
| Subject | `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/OrderProcessedEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:76` "inline userver::engine::TaskWithResult<std::unique_ptr<OrderProcessedEndpointSource>> MakeOrderProcessedEndpointSource(" / `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:74` "struct OrderProcessedEndpointSourceDependencies {};" / `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:84` "return std::make_unique<OrderProcessedEndpointSource>();" — `subject:2da99082865c rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:76` "inline userver::engine::TaskWithResult<std::unique_ptr<OrderProcessedEndpointSource>> MakeOrderProcessedEndpointSource(" / `analyticsservice/internal/app/makers.generated.cpp:112` "return functions::MakeOrderProcessedEndpointSource(std::move(context), config, environment, nullptr);" — `subject:2da99082865c rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:81` "return userver::utils::Async(" / `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:82` "\"maker-MakeOrderProcessedEndpointSource\", [context = std::move(context), &environment]() mutable {" — `subject:93e212897526 rule:4ae6812ec23a`
