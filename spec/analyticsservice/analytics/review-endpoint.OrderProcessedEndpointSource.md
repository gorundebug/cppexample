# Review: OrderProcessedEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.OrderProcessedEndpointSource.md` |
| Subject | `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/OrderProcessedEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:77` "inline userver::engine::TaskWithResult<std::unique_ptr<OrderProcessedEndpointSource>> MakeOrderProcessedEndpointSource(" / `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:75` "struct OrderProcessedEndpointSourceDependencies {};" / `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:85` "return std::make_unique<OrderProcessedEndpointSource>();" — `subject:3df0942a99f8 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:77` "inline userver::engine::TaskWithResult<std::unique_ptr<OrderProcessedEndpointSource>> MakeOrderProcessedEndpointSource(" / `analyticsservice/internal/app/makers.generated.cpp:112` "return functions::MakeOrderProcessedEndpointSource(std::move(context), config, environment, nullptr);" — `subject:3df0942a99f8 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:82` "return userver::utils::Async(" / `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:83` "\"maker-MakeOrderProcessedEndpointSource\", [context = std::move(context), &environment]() mutable {" — `subject:35393c73d7db rule:4ae6812ec23a`
