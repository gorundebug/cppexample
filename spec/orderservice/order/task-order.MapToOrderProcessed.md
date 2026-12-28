# Task: `MapToOrderProcessed`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `map` |
| File | `orderservice/internal/functions/order/map_to_order_processed.hpp` |
| Test | `orderservice/internal/functions/order/map_to_order_processed_test.cpp` |
| Service | `Order Service` |


## Behaviour

Create an OrderProcessed event from each order result or timeout.
Give each result a deterministic event ID derived from the order ID, result kind and sorted item IDs. The same logical result retains its identity on replay.
Preserve the order ID, status, and processing time. Count all item results and reserved items; for unsuccessful orders use the final status as the failure reason.





## Stream types
- Input: `OrderState` — `orderservice/internal/types/order_state.hpp`
- Output: `OrderProcessed` — `model_cpp/include/example/model/types/order_processed.hpp`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `map` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `C++/userver` section
- [x] Open `orderservice/internal/functions/order/map_to_order_processed.hpp` and preserve its generated contract
- [x] Inspect input type `OrderState` in `orderservice/internal/types/order_state.hpp`
- [x] Inspect output type `OrderProcessed` in `model_cpp/include/example/model/types/order_processed.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `orderservice/internal/functions/order/map_to_order_processed_test.cpp`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task orderservice/cppUserver/order/MapToOrderProcessed/operator"` and record answers through the checker (task ledger `review-order.MapToOrderProcessed.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] orderservice/order/task-order.MapToOrderProcessed.md — MapToOrderProcessed — C++/userver — done`