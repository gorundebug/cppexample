# Review: OrderProcessedEndpointSink

| Field | Value |
|-------|-------|
| Task | `task-endpoint.OrderProcessedEndpointSink.md` |
| Subject | `orderservice/internal/functions/endpoint/order_processed_endpoint_sink.hpp` |
| Identity | `orderservice/cppUserver/endpoint/OrderProcessedEndpointSink/sink` |

- [x] SA-MAKER-003 — ok — `orderservice/internal/functions/endpoint/order_processed_endpoint_sink.hpp:65` "struct OrderProcessedEndpointSinkDependencies {};" / `orderservice/internal/functions/endpoint/order_processed_endpoint_sink.hpp:69` "MakeOrderProcessedEndpointSink(" / `orderservice/internal/functions/endpoint/order_processed_endpoint_sink.hpp:40` "return " — `subject:910173f09e68 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/internal/functions/endpoint/order_processed_endpoint_sink.hpp:69` "MakeOrderProcessedEndpointSink(" / `orderservice/internal/app/makers.generated.cpp:133` "MakeOrderProcessedEndpointSink(" — `subject:910173f09e68 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `orderservice/internal/functions/endpoint/order_processed_endpoint_sink.hpp:47` "message.key = value.order_id;" / `orderservice/internal/functions/endpoint/order_processed_endpoint_sink.hpp:48` "message.value =" — "Nothing described is missing: the complete event is sent with the order ID as the key. Statements about consumers belong to the source. Not mentioned: a failed delivery is logged and the order itself is not affected." — `subject:2b5813277fff rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `orderservice/internal/functions/endpoint/order_processed_endpoint_sink_test.cpp:64` "\"broker unavailable\"" — "order_processed_endpoint_sink_test.cpp: updated, current; checks the key, the complete payload and that a failed delivery is logged." — `subject:8519f30a53b6 rule:0216d2d38799`
