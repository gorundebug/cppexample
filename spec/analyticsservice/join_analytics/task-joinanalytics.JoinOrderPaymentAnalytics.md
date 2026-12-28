# Task: `JoinOrderPaymentAnalytics`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `join` |
| File | `analyticsservice/internal/functions/joinanalytics/join_order_payment_analytics.hpp` |
| Test | `analyticsservice/internal/functions/joinanalytics/join_order_payment_analytics_test.cpp` |
| Service | `Analytics Service` |


## Behaviour

Join matching order and payment analytics events and emit their combined total.




## Stream types
- Input: `AnalyticsEvent` — `analyticsservice/internal/types/analytics_event.hpp`
- Output: `AnalyticsResult` — `analyticsservice/internal/types/analytics_result.hpp`
- Key: `AnalyticsKey` — `analyticsservice/internal/types/analytics_key.hpp`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `join` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `C++/userver` section
- [x] Open `analyticsservice/internal/functions/joinanalytics/join_order_payment_analytics.hpp` and preserve its generated contract
- [x] Inspect input type `AnalyticsEvent` in `analyticsservice/internal/types/analytics_event.hpp`
- [x] Inspect output type `AnalyticsResult` in `analyticsservice/internal/types/analytics_result.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `analyticsservice/internal/functions/joinanalytics/join_order_payment_analytics_test.cpp`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task analyticsservice/cppUserver/joinanalytics/JoinOrderPaymentAnalytics/operator"` and record answers through the checker (task ledger `review-joinanalytics.JoinOrderPaymentAnalytics.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] analyticsservice/join_analytics/task-joinanalytics.JoinOrderPaymentAnalytics.md — JoinOrderPaymentAnalytics — C++/userver — done`