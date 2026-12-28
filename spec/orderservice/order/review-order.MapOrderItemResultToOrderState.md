# Review: MapOrderItemResultToOrderState

| Field | Value |
|-------|-------|
| Task | `task-order.MapOrderItemResultToOrderState.md` |
| Subject | `orderservice/internal/functions/order/map_order_item_result_to_order_state.hpp` |
| Identity | `orderservice/cppUserver/order/MapOrderItemResultToOrderState/operator` |

- [x] SA-MAKER-003 — ok — `orderservice/internal/functions/order/map_order_item_result_to_order_state.hpp:52` "struct MapOrderItemResultToOrderStateDependencies {};" / `orderservice/internal/functions/order/map_order_item_result_to_order_state.hpp:68` "return std::make_unique<MapOrderItemResultToOrderState>();" / `orderservice/internal/functions/order/map_order_item_result_to_order_state.hpp:56` "MakeMapOrderItemResultToOrderState(" — `subject:8a958fd59d30 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/internal/functions/order/map_order_item_result_to_order_state.hpp:56` "MakeMapOrderItemResultToOrderState(" / `orderservice/internal/app/makers.generated.cpp:41` "MakeMapOrderItemResultToOrderState(" — `subject:8a958fd59d30 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `orderservice/internal/functions/order/map_order_item_result_to_order_state.hpp:44` "value.reserved ? \"CONFIRMED\" : \"PARTIALLY_CONFIRMED\"," / `orderservice/internal/functions/order/map_order_item_result_to_order_state.hpp:45` "{value}," — "Nothing described is missing: one result, its order ID, the status by reservation and the time are set." — `subject:22c7eac90428 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `orderservice/internal/functions/order/map_order_item_result_to_order_state_test.cpp:57` "EXPECT_EQ(out.value->status, \"PARTIALLY_CONFIRMED\");" — "map_order_item_result_to_order_state_test.cpp: updated, current; checks both statuses, the item result and the time." — `subject:bc32d8d61041 rule:0216d2d38799`
