# Task: `CountOrderProcessed`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `process` |
| File | `analyticsservice/internal/functions/analytics/count_order_processed.hpp` |
| Test | `analyticsservice/internal/functions/analytics/count_order_processed_test.cpp` |
| Service | `Analytics Service` |


## Behaviour

Count successful and unsuccessful order result events once per event ID in a bounded window of the last 65536 distinct IDs per service instance, then return every event unchanged for acknowledgement.
This is local observability state; restart, rebalance to another instance or eviction may allow recounting.





## Stream types
- Input: `OrderProcessed` — `model_cpp/include/example/model/types/order_processed.hpp`
- Output: `OrderProcessed` — `model_cpp/include/example/model/types/order_processed.hpp`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `process` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `C++/userver` section
- [x] Open `analyticsservice/internal/functions/analytics/count_order_processed.hpp` and preserve its generated contract
- [x] Inspect input type `OrderProcessed` in `model_cpp/include/example/model/types/order_processed.hpp`
- [x] Inspect output type `OrderProcessed` in `model_cpp/include/example/model/types/order_processed.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `./scripts/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/internal/functions/analytics/count_order_processed_test.cpp`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/cppUserver/analytics/CountOrderProcessed/operator"` and record answers through the checker (task ledger `review-analytics.CountOrderProcessed.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/analytics/task-analytics.CountOrderProcessed.md — CountOrderProcessed — C++/userver — done`