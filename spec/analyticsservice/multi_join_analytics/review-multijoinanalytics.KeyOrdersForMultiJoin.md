# Review: KeyOrdersForMultiJoin

| Field | Value |
|-------|-------|
| Task | `task-multijoinanalytics.KeyOrdersForMultiJoin.md` |
| Subject | `analyticsservice/internal/functions/multijoinanalytics/key_orders_for_multi_join.hpp` |
| Identity | `analyticsservice/cppUserver/multijoinanalytics/KeyOrdersForMultiJoin/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_orders_for_multi_join.hpp:43` "inline userver::engine::TaskWithResult<std::unique_ptr<KeyOrdersForMultiJoin>> MakeKeyOrdersForMultiJoin(" / `analyticsservice/internal/functions/multijoinanalytics/key_orders_for_multi_join.hpp:41` "struct KeyOrdersForMultiJoinDependencies {};" / `analyticsservice/internal/functions/multijoinanalytics/key_orders_for_multi_join.hpp:53` "return std::make_unique<KeyOrdersForMultiJoin>();" — `subject:cf0423fbf966 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_orders_for_multi_join.hpp:43` "inline userver::engine::TaskWithResult<std::unique_ptr<KeyOrdersForMultiJoin>> MakeKeyOrdersForMultiJoin(" / `analyticsservice/internal/app/makers.generated.cpp:175` "return functions::MakeKeyOrdersForMultiJoin(std::move(context), config, environment, nullptr);" — `subject:cf0423fbf966 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_orders_for_multi_join.hpp:48` "return userver::utils::Async(" / `analyticsservice/internal/functions/multijoinanalytics/key_orders_for_multi_join.hpp:49` "\"make-key_orders_for_multi_join\", [context = std::move(context), &environment]() mutable {" — `subject:34450b002ba4 rule:4ae6812ec23a`
