# Task 1/26: `AdvanceCycleAnalytics`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `map` |
| File | `analyticsservice/internal/functions/cycleanalytics/advance_cycle_analytics.hpp` |
| Test | `analyticsservice/internal/functions/cycleanalytics/advance_cycle_analytics_test.cpp` |
| Service | `Analytics Service` |


## Behaviour

Increment the cycle counter while preserving the analytics event identity.




## Stream types
- Input: `AnalyticsEvent` — `analyticsservice/internal/types/analytics_event.hpp`
- Output: `AnalyticsEvent` — `analyticsservice/internal/types/analytics_event.hpp`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `C++/userver` section
- [x] Open `analyticsservice/internal/functions/cycleanalytics/advance_cycle_analytics.hpp` and preserve its generated contract
- [x] Inspect input type `AnalyticsEvent` in `analyticsservice/internal/types/analytics_event.hpp`
- [x] Inspect output type `AnalyticsEvent` in `analyticsservice/internal/types/analytics_event.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `./scripts/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/internal/functions/cycleanalytics/advance_cycle_analytics_test.cpp`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/task1.md — AdvanceCycleAnalytics — C++/userver — done`