# Review: KeyOrdersForMultiJoin

| Field | Value |
|-------|-------|
| Task | `task-multijoinanalytics.KeyOrdersForMultiJoin.md` |
| Subject | `analyticsservice/internal/functions/multijoinanalytics/key_orders_for_multi_join.hpp` |
| Identity | `analyticsservice/cppUserver/multijoinanalytics/KeyOrdersForMultiJoin/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_orders_for_multi_join.hpp:41` "struct KeyOrdersForMultiJoinDependencies {};" / `analyticsservice/internal/functions/multijoinanalytics/key_orders_for_multi_join.hpp:57` "return std::make_unique<KeyOrdersForMultiJoin>();" / `analyticsservice/internal/functions/multijoinanalytics/key_orders_for_multi_join.hpp:44` "MakeKeyOrdersForMultiJoin(" — `subject:fc79a38be11a rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_orders_for_multi_join.hpp:44` "MakeKeyOrdersForMultiJoin(" / `analyticsservice/internal/app/makers.generated.cpp:279` "MakeKeyOrdersForMultiJoin(" — `subject:fc79a38be11a rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_orders_for_multi_join.hpp:37` "make_key_value(value.key, value)" — "Nothing described is missing: the event is keyed by its correlation key and passed on as it is." — `subject:458f811311ff rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_orders_for_multi_join_test.cpp:20` "EXPECT_EQ(out.values[0].second.kind, value.kind);" — "key_orders_for_multi_join_test.cpp: unchanged and current; checks the key and every field of the value." — `subject:613b2bd9e3a0 rule:0216d2d38799`
