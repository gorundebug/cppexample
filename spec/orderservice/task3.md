# Task 3/8: `MapToOrderState`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `map` |
| File | `orderservice/internal/functions/order/map_to_order_state.hpp` |
| Test | `orderservice/internal/functions/order/map_to_order_state_test.cpp` |
| Service | `Order Service` |


## Behaviour

Produce a TIMED_OUT order result that preserves the order ID and submitted total.
Do not add item results at this stage; results received before the timeout are included in the final response.





## Stream types
- Input: `Order` — `orderservice/internal/types/order.hpp`
- Output: `OrderState` — `orderservice/internal/types/order_state.hpp`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `C++/userver` section
- [x] Open `orderservice/internal/functions/order/map_to_order_state.hpp` and preserve its generated contract
- [x] Inspect input type `Order` in `orderservice/internal/types/order.hpp`
- [x] Inspect output type `OrderState` in `orderservice/internal/types/order_state.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `./scripts/test.generated.sh`
- [x] Implement meaningful assertions in `orderservice/internal/functions/order/map_to_order_state_test.cpp`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] orderservice/task3.md — MapToOrderState — C++/userver — done`