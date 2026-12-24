# Review: KeyPaymentsForJoin

| Field | Value |
|-------|-------|
| Task | `task-joinanalytics.KeyPaymentsForJoin.md` |
| Subject | `analyticsservice/internal/functions/joinanalytics/key_payments_for_join.hpp` |
| Identity | `analyticsservice/cppUserver/joinanalytics/KeyPaymentsForJoin/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/joinanalytics/key_payments_for_join.hpp:43` "inline userver::engine::TaskWithResult<std::unique_ptr<KeyPaymentsForJoin>> MakeKeyPaymentsForJoin(" / `analyticsservice/internal/functions/joinanalytics/key_payments_for_join.hpp:41` "struct KeyPaymentsForJoinDependencies {};" / `analyticsservice/internal/functions/joinanalytics/key_payments_for_join.hpp:53` "return std::make_unique<KeyPaymentsForJoin>();" — `subject:b1c8934f069a rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/joinanalytics/key_payments_for_join.hpp:43` "inline userver::engine::TaskWithResult<std::unique_ptr<KeyPaymentsForJoin>> MakeKeyPaymentsForJoin(" / `analyticsservice/internal/app/makers.generated.cpp:184` "return functions::MakeKeyPaymentsForJoin(std::move(context), config, environment, nullptr);" — `subject:b1c8934f069a rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/joinanalytics/key_payments_for_join.hpp:48` "return userver::utils::Async(" / `analyticsservice/internal/functions/joinanalytics/key_payments_for_join.hpp:49` "\"make-key_payments_for_join\", [context = std::move(context), &environment]() mutable {" — `subject:19a8e4d3505f rule:4ae6812ec23a`
