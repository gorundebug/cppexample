# Review: ProcessOrderItemSink

| Field | Value |
|-------|-------|
| Task | `task-endpoint.ProcessOrderItemSink.md` |
| Subject | `orderservice/internal/functions/endpoint/process_order_item_sink.hpp` |
| Identity | `orderservice/cppUserver/endpoint/ProcessOrderItemSink/sink` |

- [x] SA-MAKER-003 — ok — `orderservice/internal/functions/endpoint/process_order_item_sink.hpp:119` "struct ProcessOrderItemSinkDependencies {};" / `orderservice/internal/functions/endpoint/process_order_item_sink.hpp:122` "MakeProcessOrderItemSink(" / `orderservice/internal/functions/endpoint/process_order_item_sink.hpp:48` "return " — `subject:5f1e3488c1a4 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/internal/functions/endpoint/process_order_item_sink.hpp:122` "MakeProcessOrderItemSink(" / `orderservice/internal/app/makers.generated.cpp:101` "MakeProcessOrderItemSink(" — `subject:5f1e3488c1a4 rule:dbc8eaff63e2`
- [x] SA-ERROR-002 — ok — `orderservice/internal/functions/endpoint/process_order_item_sink.hpp:94` "LogError(*logger_, \"order item request failed\", error);" / `orderservice/internal/functions/endpoint/process_order_item_sink.hpp:105` "ErrorText(error)," / `orderservice/internal/functions/endpoint/process_order_item_sink.hpp:109` "LogError(*logger_, \"order item failure was not delivered\"," / `orderservice/internal/functions/endpoint/process_order_item_sink.hpp:110` "std::current_exception());" — `subject:acd095f5793f rule:c3948681de40`
- [x] SA-TASK-006 — ok — `orderservice/internal/functions/endpoint/process_order_item_sink.hpp:85` "state.unit_price," / `orderservice/internal/functions/endpoint/process_order_item_sink.hpp:103` "\"PROCESSING_ERROR\"," — "Nothing described is missing: the response is combined with the original item and a failed call gives a non-reserved result with its message." — `subject:4151472fa2e5 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `orderservice/internal/functions/endpoint/process_order_item_sink_test.cpp:60` "EXPECT_EQ(stream.values[1].status, \"PROCESSING_ERROR\");" — "process_order_item_sink_test.cpp: updated, current; checks the request, the combined response, the result of a failed call and its log." — `subject:d5530c4fd2c7 rule:0216d2d38799`
