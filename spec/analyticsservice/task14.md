# Task 14/26: `RouteAnalyticsResult`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `case` |
| File | `analyticsservice/internal/functions/multijoinanalytics/route_analytics_result.hpp` |
| Test | `analyticsservice/internal/functions/multijoinanalytics/route_analytics_result_test.cpp` |
| Service | `Analytics Service` |


## Behaviour

Route high-value analytics results to the first branch and all others to the second branch.




## Stream types
- Input: `AnalyticsResult` — `analyticsservice/internal/types/analytics_result.hpp`
- Output: `AnalyticsResult` — `analyticsservice/internal/types/analytics_result.hpp`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `C++/userver` section
- [x] Open `analyticsservice/internal/functions/multijoinanalytics/route_analytics_result.hpp` and preserve its generated contract
- [x] Inspect input type `AnalyticsResult` in `analyticsservice/internal/types/analytics_result.hpp`
- [x] Inspect output type `AnalyticsResult` in `analyticsservice/internal/types/analytics_result.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `./scripts/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/internal/functions/multijoinanalytics/route_analytics_result_test.cpp`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/task14.md — RouteAnalyticsResult — C++/userver — done`