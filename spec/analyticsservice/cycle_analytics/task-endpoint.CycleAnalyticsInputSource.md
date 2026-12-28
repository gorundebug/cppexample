# Task: `CycleAnalyticsInputSource`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `custom-source` |
| File | `analyticsservice/internal/functions/endpoint/cycle_analytics_input_source.hpp` |
| Test | `analyticsservice/internal/functions/endpoint/cycle_analytics_input_source_test.cpp` |
| Service | `Analytics Service` |


## Behaviour

Produce one analytics event with key cycle and value 0 that starts the finite feedback cycle.




## Stream types
- Emits into graph: `AnalyticsEvent` — `analyticsservice/internal/types/analytics_event.hpp`

## Checklist

- [x] Read `servicegen://authoring/endpoint-handlers` for the `custom-source` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `C++/userver` section
- [x] Open `analyticsservice/internal/functions/endpoint/cycle_analytics_input_source.hpp` and preserve its generated contract
- [x] Inspect emitted message type `AnalyticsEvent` in `analyticsservice/internal/types/analytics_event.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `analyticsservice/internal/functions/endpoint/cycle_analytics_input_source_test.cpp`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/cppUserver/endpoint/CycleAnalyticsInputSource/source"` and record answers through the checker (task ledger `review-endpoint.CycleAnalyticsInputSource.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/cycle_analytics/task-endpoint.CycleAnalyticsInputSource.md — CycleAnalyticsInputSource — C++/userver — done`