# Review: KeyPaymentsForMultiJoin

| Field | Value |
|-------|-------|
| Task | `task-multijoinanalytics.KeyPaymentsForMultiJoin.md` |
| Subject | `analyticsservice/internal/functions/multijoinanalytics/key_payments_for_multi_join.hpp` |
| Identity | `analyticsservice/cppUserver/multijoinanalytics/KeyPaymentsForMultiJoin/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_payments_for_multi_join.hpp:43` "inline userver::engine::TaskWithResult<std::unique_ptr<KeyPaymentsForMultiJoin>> MakeKeyPaymentsForMultiJoin(" / `analyticsservice/internal/functions/multijoinanalytics/key_payments_for_multi_join.hpp:41` "struct KeyPaymentsForMultiJoinDependencies {};" / `analyticsservice/internal/functions/multijoinanalytics/key_payments_for_multi_join.hpp:53` "return std::make_unique<KeyPaymentsForMultiJoin>();" — `subject:70e7021571a6 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_payments_for_multi_join.hpp:43` "inline userver::engine::TaskWithResult<std::unique_ptr<KeyPaymentsForMultiJoin>> MakeKeyPaymentsForMultiJoin(" / `analyticsservice/internal/app/makers.generated.cpp:193` "return functions::MakeKeyPaymentsForMultiJoin(std::move(context), config, environment, nullptr);" — `subject:70e7021571a6 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_payments_for_multi_join.hpp:48` "return userver::utils::Async(" / `analyticsservice/internal/functions/multijoinanalytics/key_payments_for_multi_join.hpp:49` "\"make-key_payments_for_multi_join\", [context = std::move(context), &environment]() mutable {" — `subject:7eabc23a4b6c rule:4ae6812ec23a`
