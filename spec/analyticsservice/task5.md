# Task 5/26: `CountOrderProcessed`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `process` |
| File | `analyticsservice/internal/functions/analytics/count_order_processed.hpp` |
| Test | `analyticsservice/internal/functions/analytics/count_order_processed_test.cpp` |
| Service | `Analytics Service` |


## Behaviour

Count successful and unsuccessful orders independently, then return the event unchanged.





## Stream types
- Input: `OrderProcessed` — `model_cpp/include/example/model/types/order_processed.hpp`
- Output: `OrderProcessed` — `model_cpp/include/example/model/types/order_processed.hpp`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `C++/userver` section
- [x] Open `analyticsservice/internal/functions/analytics/count_order_processed.hpp` and preserve its generated contract
- [x] Inspect input type `OrderProcessed` in `model_cpp/include/example/model/types/order_processed.hpp`
- [x] Inspect output type `OrderProcessed` in `model_cpp/include/example/model/types/order_processed.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `./scripts/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/internal/functions/analytics/count_order_processed_test.cpp`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/task5.md — CountOrderProcessed — C++/userver — done`