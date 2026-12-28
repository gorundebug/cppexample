# Task: `SubstreamAnalyticsResultSink`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `custom-sink` |
| File | `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp` |
| Test | `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink_test.cpp` |
| Service | `Analytics Service` |


## Behaviour

Accept only the SubStream result with key substream and total 14; return an error for any other result.




## Stream types
- Input: `AnalyticsResult` — `analyticsservice/internal/types/analytics_result.hpp`

## Checklist

- [x] Read `servicegen://authoring/endpoint-handlers` for the `custom-sink` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `C++/userver` section
- [x] Open `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp` and preserve its generated contract
- [x] Inspect input type `AnalyticsResult` in `analyticsservice/internal/types/analytics_result.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink_test.cpp`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/cppUserver/endpoint/SubstreamAnalyticsResultSink/sink"` and record answers through the checker (task ledger `review-endpoint.SubstreamAnalyticsResultSink.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/invoke_substream_analytics/task-endpoint.SubstreamAnalyticsResultSink.md — SubstreamAnalyticsResultSink — C++/userver — done`