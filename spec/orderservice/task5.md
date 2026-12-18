# Task 5/8: `SoftDeadline`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `delay` |
| File | `orderservice/internal/functions/order/soft_deadline.hpp` |
| Test | `orderservice/internal/functions/order/soft_deadline_test.cpp` |
| Service | `Order Service` |


## Behaviour

Trigger the timeout branch shortly before the request deadline, leaving the configured duration to assemble a response.
When no request deadline exists, use the configured duration itself. Never wait past an existing deadline.





## Stream types
- Input: `Order` — `orderservice/internal/types/order.hpp`
- Output: `Order` — `orderservice/internal/types/order.hpp`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `C++/userver` section
- [x] Open `orderservice/internal/functions/order/soft_deadline.hpp` and preserve its generated contract
- [x] Inspect input type `Order` in `orderservice/internal/types/order.hpp`
- [x] Inspect output type `Order` in `orderservice/internal/types/order.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `./scripts/test.generated.sh`
- [x] Implement meaningful assertions in `orderservice/internal/functions/order/soft_deadline_test.cpp`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] orderservice/task5.md — SoftDeadline — C++/userver — done`