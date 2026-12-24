# Review: KeyOrdersForJoin

| Field | Value |
|-------|-------|
| Task | `task-joinanalytics.KeyOrdersForJoin.md` |
| Subject | `analyticsservice/internal/functions/joinanalytics/key_orders_for_join.hpp` |
| Identity | `analyticsservice/cppUserver/joinanalytics/KeyOrdersForJoin/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/joinanalytics/key_orders_for_join.hpp:43` "inline userver::engine::TaskWithResult<std::unique_ptr<KeyOrdersForJoin>> MakeKeyOrdersForJoin(" / `analyticsservice/internal/functions/joinanalytics/key_orders_for_join.hpp:41` "struct KeyOrdersForJoinDependencies {};" / `analyticsservice/internal/functions/joinanalytics/key_orders_for_join.hpp:53` "return std::make_unique<KeyOrdersForJoin>();" — `subject:7a5435b09e0d rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/joinanalytics/key_orders_for_join.hpp:43` "inline userver::engine::TaskWithResult<std::unique_ptr<KeyOrdersForJoin>> MakeKeyOrdersForJoin(" / `analyticsservice/internal/app/makers.generated.cpp:166` "return functions::MakeKeyOrdersForJoin(std::move(context), config, environment, nullptr);" — `subject:7a5435b09e0d rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/joinanalytics/key_orders_for_join.hpp:48` "return userver::utils::Async(" / `analyticsservice/internal/functions/joinanalytics/key_orders_for_join.hpp:49` "\"make-key_orders_for_join\", [context = std::move(context), &environment]() mutable {" — `subject:cd5085ce03ae rule:4ae6812ec23a`
