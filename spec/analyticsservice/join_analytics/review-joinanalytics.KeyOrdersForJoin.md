# Review: KeyOrdersForJoin

| Field | Value |
|-------|-------|
| Task | `task-joinanalytics.KeyOrdersForJoin.md` |
| Subject | `analyticsservice/internal/functions/joinanalytics/key_orders_for_join.hpp` |
| Identity | `analyticsservice/cppUserver/joinanalytics/KeyOrdersForJoin/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/joinanalytics/key_orders_for_join.hpp:41` "struct KeyOrdersForJoinDependencies {};" / `analyticsservice/internal/functions/joinanalytics/key_orders_for_join.hpp:56` "return std::make_unique<KeyOrdersForJoin>();" / `analyticsservice/internal/functions/joinanalytics/key_orders_for_join.hpp:44` "MakeKeyOrdersForJoin(" — `subject:a0d19cef621b rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/joinanalytics/key_orders_for_join.hpp:44` "MakeKeyOrdersForJoin(" / `analyticsservice/internal/app/makers.generated.cpp:263` "MakeKeyOrdersForJoin(" — `subject:a0d19cef621b rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/internal/functions/joinanalytics/key_orders_for_join.hpp:37` "make_key_value(value.key, value)" — "Nothing described is missing: the event is keyed by its correlation key and passed on as it is." — `subject:7c0ad82eec1f rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/internal/functions/joinanalytics/key_orders_for_join_test.cpp:20` "EXPECT_EQ(out.values[0].second.kind, value.kind);" — "key_orders_for_join_test.cpp: unchanged and current; checks the key and every field of the value." — `subject:22a679917d15 rule:0216d2d38799`
