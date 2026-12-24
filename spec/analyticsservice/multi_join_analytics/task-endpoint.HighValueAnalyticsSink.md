# Task: `HighValueAnalyticsSink`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `custom-sink` |
| File | `analyticsservice/internal/functions/endpoint/high_value_analytics_sink.hpp` |
| Test | `analyticsservice/internal/functions/endpoint/high_value_analytics_sink_test.cpp` |
| Service | `Analytics Service` |


## Behaviour

Validate analytics results routed to the high-value Case branch.




## Stream types
- Input: `AnalyticsResult` — `analyticsservice/internal/types/analytics_result.hpp`

## Checklist

- [x] Read `servicegen://authoring/endpoint-handlers` for the `custom-sink` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `C++/userver` section
- [x] Open `analyticsservice/internal/functions/endpoint/high_value_analytics_sink.hpp` and preserve its generated contract
- [x] Inspect input type `AnalyticsResult` in `analyticsservice/internal/types/analytics_result.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `./scripts/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/internal/functions/endpoint/high_value_analytics_sink_test.cpp`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/cppUserver/endpoint/HighValueAnalyticsSink/sink"` and record answers through the checker (task ledger `review-endpoint.HighValueAnalyticsSink.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/multi_join_analytics/task-endpoint.HighValueAnalyticsSink.md — HighValueAnalyticsSink — C++/userver — done`