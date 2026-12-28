# Review: KeyShipmentsForMultiJoin

| Field | Value |
|-------|-------|
| Task | `task-multijoinanalytics.KeyShipmentsForMultiJoin.md` |
| Subject | `analyticsservice/internal/functions/multijoinanalytics/key_shipments_for_multi_join.hpp` |
| Identity | `analyticsservice/cppUserver/multijoinanalytics/KeyShipmentsForMultiJoin/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_shipments_for_multi_join.hpp:41` "struct KeyShipmentsForMultiJoinDependencies {};" / `analyticsservice/internal/functions/multijoinanalytics/key_shipments_for_multi_join.hpp:58` "return std::make_unique<KeyShipmentsForMultiJoin>();" / `analyticsservice/internal/functions/multijoinanalytics/key_shipments_for_multi_join.hpp:45` "MakeKeyShipmentsForMultiJoin(" — `subject:ede3af11aee5 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_shipments_for_multi_join.hpp:45` "MakeKeyShipmentsForMultiJoin(" / `analyticsservice/internal/app/makers.generated.cpp:327` "MakeKeyShipmentsForMultiJoin(" — `subject:ede3af11aee5 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_shipments_for_multi_join.hpp:37` "make_key_value(value.key, value)" — "Nothing described is missing: the event is keyed by its correlation key and passed on as it is." — `subject:99f7a6d404ad rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_shipments_for_multi_join_test.cpp:20` "EXPECT_EQ(out.values[0].second.kind, value.kind);" — "key_shipments_for_multi_join_test.cpp: unchanged and current; checks the key and every field of the value." — `subject:57e81f539864 rule:0216d2d38799`
