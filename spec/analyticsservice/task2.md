# Task 2/26: `BuildSubstreamAnalyticsResult`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `map` |
| File | `analyticsservice/internal/functions/substreamanalytics/build_substream_analytics_result.hpp` |
| Test | `analyticsservice/internal/functions/substreamanalytics/build_substream_analytics_result_test.cpp` |
| Service | `Analytics Service` |


## Behaviour

Transform one callable SubStream input into its analytics result.




## Stream types
- Input: `AnalyticsEvent` — `analyticsservice/internal/types/analytics_event.hpp`
- Output: `AnalyticsResult` — `analyticsservice/internal/types/analytics_result.hpp`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `C++/userver` section
- [x] Open `analyticsservice/internal/functions/substreamanalytics/build_substream_analytics_result.hpp` and preserve its generated contract
- [x] Inspect input type `AnalyticsEvent` in `analyticsservice/internal/types/analytics_event.hpp`
- [x] Inspect output type `AnalyticsResult` in `analyticsservice/internal/types/analytics_result.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `./scripts/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/internal/functions/substreamanalytics/build_substream_analytics_result_test.cpp`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/task2.md — BuildSubstreamAnalyticsResult — C++/userver — done`