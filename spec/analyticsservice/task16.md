# Task 16/26: `AnalyticsScheduleSource`

> Rules: [`spec/rules.md`](../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `schedule-source` |
| File | `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp` |
| Test | `analyticsservice/internal/functions/cron/analytics_schedule_source_test.cpp` |
| Service | `Analytics Service` |


## Behaviour

Create an analytics job message identifying the local scheduled firing.





## Stream types
- Emits into graph: `AnalyticsKey` — `analyticsservice/internal/types/analytics_key.hpp`

## Checklist

- [x] Read [`spec/rules.md`](../rules.md), especially the `C++/userver` section
- [x] Open `analyticsservice/internal/functions/cron/analytics_schedule_source.hpp` and preserve its generated contract
- [x] Inspect emitted message type `AnalyticsKey` in `analyticsservice/internal/types/analytics_key.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `./scripts/test.generated.sh`
- [x] Implement meaningful assertions in `analyticsservice/internal/functions/cron/analytics_schedule_source_test.cpp`
- [x] Re-read this checklist
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/task16.md — AnalyticsScheduleSource — C++/userver — done`