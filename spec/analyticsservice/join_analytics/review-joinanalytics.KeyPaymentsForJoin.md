# Review: KeyPaymentsForJoin

| Field | Value |
|-------|-------|
| Task | `task-joinanalytics.KeyPaymentsForJoin.md` |
| Subject | `analyticsservice/internal/functions/joinanalytics/key_payments_for_join.hpp` |
| Identity | `analyticsservice/cppUserver/joinanalytics/KeyPaymentsForJoin/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/joinanalytics/key_payments_for_join.hpp:41` "struct KeyPaymentsForJoinDependencies {};" / `analyticsservice/internal/functions/joinanalytics/key_payments_for_join.hpp:56` "return std::make_unique<KeyPaymentsForJoin>();" / `analyticsservice/internal/functions/joinanalytics/key_payments_for_join.hpp:44` "MakeKeyPaymentsForJoin(" — `subject:81feaeabb771 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/joinanalytics/key_payments_for_join.hpp:44` "MakeKeyPaymentsForJoin(" / `analyticsservice/internal/app/makers.generated.cpp:295` "MakeKeyPaymentsForJoin(" — `subject:81feaeabb771 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/internal/functions/joinanalytics/key_payments_for_join.hpp:37` "make_key_value(value.key, value)" — "Nothing described is missing: the event is keyed by its correlation key and passed on as it is." — `subject:1e8b81d2f2cb rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/internal/functions/joinanalytics/key_payments_for_join_test.cpp:20` "EXPECT_EQ(out.values[0].second.kind, value.kind);" — "key_payments_for_join_test.cpp: unchanged and current; checks the key and every field of the value." — `subject:5c24b7f83e12 rule:0216d2d38799`
