# Review: MapOrderItemResultToOrderState

| Field | Value |
|-------|-------|
| Task | `task-order.MapOrderItemResultToOrderState.md` |
| Subject | `orderservice/internal/functions/order/map_order_item_result_to_order_state.hpp` |
| Identity | `orderservice/cppUserver/order/MapOrderItemResultToOrderState/operator` |

- [x] SA-MAKER-003 — ok — `orderservice/internal/functions/order/map_order_item_result_to_order_state.hpp:67` "inline userver::engine::TaskWithResult<std::unique_ptr<MapOrderItemResultToOrderState>> MakeMapOrderItemResultToOrderState(" / `orderservice/internal/functions/order/map_order_item_result_to_order_state.hpp:65` "struct MapOrderItemResultToOrderStateDependencies {};" / `orderservice/internal/functions/order/map_order_item_result_to_order_state.hpp:75` "return std::make_unique<MapOrderItemResultToOrderState>();" — `subject:2f47ad1e7aa2 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/internal/functions/order/map_order_item_result_to_order_state.hpp:67` "inline userver::engine::TaskWithResult<std::unique_ptr<MapOrderItemResultToOrderState>> MakeMapOrderItemResultToOrderState(" / `orderservice/internal/app/makers.generated.cpp:33` "return functions::MakeMapOrderItemResultToOrderState(std::move(context), config, environment, nullptr);" — `subject:2f47ad1e7aa2 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `orderservice/internal/functions/order/map_order_item_result_to_order_state.hpp:72` "return userver::utils::Async(" / `orderservice/internal/functions/order/map_order_item_result_to_order_state.hpp:73` "\"maker-MakeMapOrderItemResultToOrderState\", [context = std::move(context), &environment]() mutable {" — `subject:7968336b7d3e rule:4ae6812ec23a`
