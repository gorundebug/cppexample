# Review: OrderProcessedEndpointSink

| Field | Value |
|-------|-------|
| Task | `task-endpoint.OrderProcessedEndpointSink.md` |
| Subject | `orderservice/internal/functions/endpoint/order_processed_endpoint_sink.hpp` |
| Identity | `orderservice/cppUserver/endpoint/OrderProcessedEndpointSink/sink` |

- [x] SA-MAKER-003 — ok — `orderservice/internal/functions/endpoint/order_processed_endpoint_sink.hpp:56` "inline userver::engine::TaskWithResult<std::unique_ptr<OrderProcessedEndpointSink>> MakeOrderProcessedEndpointSink(" / `orderservice/internal/functions/endpoint/order_processed_endpoint_sink.hpp:54` "struct OrderProcessedEndpointSinkDependencies {};" / `orderservice/internal/functions/endpoint/order_processed_endpoint_sink.hpp:64` "return std::make_unique<OrderProcessedEndpointSink>();" — `subject:f35573842e01 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/internal/functions/endpoint/order_processed_endpoint_sink.hpp:56` "inline userver::engine::TaskWithResult<std::unique_ptr<OrderProcessedEndpointSink>> MakeOrderProcessedEndpointSink(" / `orderservice/internal/app/makers.generated.cpp:87` "return functions::MakeOrderProcessedEndpointSink(std::move(context), config, environment, nullptr);" — `subject:f35573842e01 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `orderservice/internal/functions/endpoint/order_processed_endpoint_sink.hpp:61` "return userver::utils::Async(" / `orderservice/internal/functions/endpoint/order_processed_endpoint_sink.hpp:62` "\"maker-MakeOrderProcessedEndpointSink\", [context = std::move(context), &environment]() mutable {" — `subject:959936d05066 rule:4ae6812ec23a`
