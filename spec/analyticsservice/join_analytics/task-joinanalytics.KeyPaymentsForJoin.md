# Task: `KeyPaymentsForJoin`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `keyBy` |
| File | `analyticsservice/internal/functions/joinanalytics/key_payments_for_join.hpp` |
| Test | `analyticsservice/internal/functions/joinanalytics/key_payments_for_join_test.cpp` |
| Service | `Analytics Service` |


## Behaviour

Key the payment analytics event by correlation key.




## Stream types
- Input: `AnalyticsEvent` — `analyticsservice/internal/types/analytics_event.hpp`
- Output: `AnalyticsEvent` — `analyticsservice/internal/types/analytics_event.hpp`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `keyBy` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `C++/userver` section
- [x] Open `analyticsservice/internal/functions/joinanalytics/key_payments_for_join.hpp` and preserve its generated contract
- [x] Inspect input type `AnalyticsEvent` in `analyticsservice/internal/types/analytics_event.hpp`
- [x] Inspect output type `AnalyticsEvent` in `analyticsservice/internal/types/analytics_event.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `analyticsservice/internal/functions/joinanalytics/key_payments_for_join_test.cpp`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/cppUserver/joinanalytics/KeyPaymentsForJoin/operator"` and record answers through the checker (task ledger `review-joinanalytics.KeyPaymentsForJoin.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/join_analytics/task-joinanalytics.KeyPaymentsForJoin.md — KeyPaymentsForJoin — C++/userver — done`