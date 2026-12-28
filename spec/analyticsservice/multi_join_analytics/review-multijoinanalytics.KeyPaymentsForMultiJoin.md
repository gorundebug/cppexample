# Review: KeyPaymentsForMultiJoin

| Field | Value |
|-------|-------|
| Task | `task-multijoinanalytics.KeyPaymentsForMultiJoin.md` |
| Subject | `analyticsservice/internal/functions/multijoinanalytics/key_payments_for_multi_join.hpp` |
| Identity | `analyticsservice/cppUserver/multijoinanalytics/KeyPaymentsForMultiJoin/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_payments_for_multi_join.hpp:41` "struct KeyPaymentsForMultiJoinDependencies {};" / `analyticsservice/internal/functions/multijoinanalytics/key_payments_for_multi_join.hpp:57` "return std::make_unique<KeyPaymentsForMultiJoin>();" / `analyticsservice/internal/functions/multijoinanalytics/key_payments_for_multi_join.hpp:44` "MakeKeyPaymentsForMultiJoin(" — `subject:d290daab0b8f rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_payments_for_multi_join.hpp:44` "MakeKeyPaymentsForMultiJoin(" / `analyticsservice/internal/app/makers.generated.cpp:311` "MakeKeyPaymentsForMultiJoin(" — `subject:d290daab0b8f rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_payments_for_multi_join.hpp:37` "make_key_value(value.key, value)" — "Nothing described is missing: the event is keyed by its correlation key and passed on as it is." — `subject:d883e8c29b86 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_payments_for_multi_join_test.cpp:20` "EXPECT_EQ(out.values[0].second.kind, value.kind);" — "key_payments_for_multi_join_test.cpp: unchanged and current; checks the key and every field of the value." — `subject:f4fdfdd48b0f rule:0216d2d38799`
