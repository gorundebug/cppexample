# Review: OrderProcessedEndpointSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.OrderProcessedEndpointSource.md` |
| Subject | `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/OrderProcessedEndpointSource/source` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:81` "struct OrderProcessedEndpointSourceDependencies {};" / `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:97` "return std::make_unique<OrderProcessedEndpointSource>();" / `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:85` "MakeOrderProcessedEndpointSource(" — `subject:0a1782c9834a rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:85` "MakeOrderProcessedEndpointSource(" / `analyticsservice/internal/app/makers.generated.cpp:167` "MakeOrderProcessedEndpointSource(" — `subject:0a1782c9834a rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:58` "if (value.event_id.empty())" / `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp:64` "message.commit();" — "Nothing described is missing: the event is decoded and its message is marked in the result callback. Statements about producers belong to the sink. Not mentioned: an event without an ID is rejected." — `subject:057cdcd542ef rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source_test.cpp:91` "EXPECT_FALSE(marked);" — "order_processed_endpoint_source_test.cpp: updated, current; checks decoding, marking only after the result, malformed events and the error output." — `subject:448ada99240d rule:0216d2d38799`
