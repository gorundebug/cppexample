# Task: `OrderProcessedEndpointSource`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `kafka-source` |
| File | `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp` |
| Test | `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source_test.cpp` |
| Service | `Analytics Service` |


## Behaviour

Exchange at-least-once OrderProcessed events keyed by order ID for partitioning. The payload has a stable event ID for consumer deduplication. Repeated publication of the same result is allowed; analytics counts each identity once within its recent-ID window.
Producers include the final status, processing time, total and confirmed item counts, and a failure reason for unsuccessful orders.
Consumers decode the event and mark its Kafka message processed only after the pipeline handles it successfully.





## Stream types
- Emits into graph: `OrderProcessed` — `model_cpp/include/example/model/types/order_processed.hpp`
- Receives graph result: `OrderProcessed` — `model_cpp/include/example/model/types/order_processed.hpp`

## Checklist

- [x] Read `servicegen://authoring/endpoint-handlers` for the `kafka-source` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `C++/userver` section
- [x] Open `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp` and preserve its generated contract
- [x] Inspect emitted message type `OrderProcessed` in `model_cpp/include/example/model/types/order_processed.hpp`
- [x] Inspect graph result type `OrderProcessed` in `model_cpp/include/example/model/types/order_processed.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `./scripts/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/internal/functions/endpoint/order_processed_endpoint_source_test.cpp`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/cppUserver/endpoint/OrderProcessedEndpointSource/source"` and record answers through the checker (task ledger `review-endpoint.OrderProcessedEndpointSource.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/analytics/task-endpoint.OrderProcessedEndpointSource.md — OrderProcessedEndpointSource — C++/userver — done`