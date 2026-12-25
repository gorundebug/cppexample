# Review: KeyShipmentsForMultiJoin

| Field | Value |
|-------|-------|
| Task | `task-multijoinanalytics.KeyShipmentsForMultiJoin.md` |
| Subject | `analyticsservice/internal/functions/multijoinanalytics/key_shipments_for_multi_join.hpp` |
| Identity | `analyticsservice/cppUserver/multijoinanalytics/KeyShipmentsForMultiJoin/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_shipments_for_multi_join.hpp:43` "inline userver::engine::TaskWithResult<std::unique_ptr<KeyShipmentsForMultiJoin>> MakeKeyShipmentsForMultiJoin(" / `analyticsservice/internal/functions/multijoinanalytics/key_shipments_for_multi_join.hpp:41` "struct KeyShipmentsForMultiJoinDependencies {};" / `analyticsservice/internal/functions/multijoinanalytics/key_shipments_for_multi_join.hpp:53` "return std::make_unique<KeyShipmentsForMultiJoin>();" — `subject:0865ed27f4f5 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/multijoinanalytics/key_shipments_for_multi_join.hpp:43` "inline userver::engine::TaskWithResult<std::unique_ptr<KeyShipmentsForMultiJoin>> MakeKeyShipmentsForMultiJoin(" / `analyticsservice/internal/app/makers.generated.cpp:202` "return functions::MakeKeyShipmentsForMultiJoin(std::move(context), config, environment, nullptr);" — `subject:0865ed27f4f5 rule:dbc8eaff63e2`
