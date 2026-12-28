# Task: `AnalyticsScheduleSource`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `schedule-source` |
| File | `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp` |
| Test | `analyticsservice/internal/functions/cron/analytics_schedule_source_test.cpp` |
| Service | `Analytics Service` |


## Behaviour

Create an analytics job message for the local scheduled firing: the word analytics, the schedule ID and the trigger ID, joined by colons.





## Stream types
- Emits into graph: `AnalyticsKey` — `analyticsservice/internal/types/analytics_key.hpp`

## Checklist

- [x] Read `servicegen://semantics/local-scheduling` for the `schedule-source` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `C++/userver` section
- [x] Open `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp` and preserve its generated contract
- [x] Inspect emitted message type `AnalyticsKey` in `analyticsservice/internal/types/analytics_key.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `analyticsservice/internal/functions/cron/analytics_schedule_source_test.cpp`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/cppUserver/cron/AnalyticsScheduleSource/source"` and record answers through the checker (task ledger `review-cron.AnalyticsScheduleSource.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/analytics_schedule/task-cron.AnalyticsScheduleSource.md — AnalyticsScheduleSource — C++/userver — done`