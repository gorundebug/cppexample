# Review: MapToOrderState

| Field | Value |
|-------|-------|
| Task | `task-order.MapToOrderState.md` |
| Subject | `orderservice/internal/functions/order/map_to_order_state.hpp` |
| Identity | `orderservice/cppUserver/order/MapToOrderState/operator` |

- [x] SA-MAKER-003 — ok — `orderservice/internal/functions/order/map_to_order_state.hpp:50` "struct MapToOrderStateDependencies {};" / `orderservice/internal/functions/order/map_to_order_state.hpp:64` "return std::make_unique<MapToOrderState>();" / `orderservice/internal/functions/order/map_to_order_state.hpp:53` "MakeMapToOrderState(" — `subject:1218e29667d9 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/internal/functions/order/map_to_order_state.hpp:53` "MakeMapToOrderState(" / `orderservice/internal/app/makers.generated.cpp:71` "MakeMapToOrderState(" — `subject:1218e29667d9 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `orderservice/internal/functions/order/map_to_order_state.hpp:42` "\"TIMED_OUT\"," / `orderservice/internal/functions/order/map_to_order_state.hpp:44` "value.total_amount," — "Nothing described is missing: the order ID, total and time are set and no item results are added." — `subject:395f64549f25 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `orderservice/internal/functions/order/map_to_order_state_test.cpp:36` "EXPECT_DOUBLE_EQ(out.value->total_amount, 42.5);" — "map_to_order_state_test.cpp: updated, current; checks the complete timeout result and its time." — `subject:cb975f9eddcf rule:0216d2d38799`
