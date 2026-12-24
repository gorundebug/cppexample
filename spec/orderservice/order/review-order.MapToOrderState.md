# Review: MapToOrderState

| Field | Value |
|-------|-------|
| Task | `task-order.MapToOrderState.md` |
| Subject | `orderservice/internal/functions/order/map_to_order_state.hpp` |
| Identity | `orderservice/cppUserver/order/MapToOrderState/operator` |

- [x] SA-MAKER-003 — ok — `orderservice/internal/functions/order/map_to_order_state.hpp:48` "inline userver::engine::TaskWithResult<std::unique_ptr<MapToOrderState>> MakeMapToOrderState(" / `orderservice/internal/functions/order/map_to_order_state.hpp:46` "struct MapToOrderStateDependencies {};" / `orderservice/internal/functions/order/map_to_order_state.hpp:56` "return std::make_unique<MapToOrderState>();" — `subject:3cf1cba6a638 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/internal/functions/order/map_to_order_state.hpp:48` "inline userver::engine::TaskWithResult<std::unique_ptr<MapToOrderState>> MakeMapToOrderState(" / `orderservice/internal/app/makers.generated.cpp:51` "return functions::MakeMapToOrderState(std::move(context), config, environment, nullptr);" — `subject:3cf1cba6a638 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `orderservice/internal/functions/order/map_to_order_state.hpp:53` "return userver::utils::Async(" / `orderservice/internal/functions/order/map_to_order_state.hpp:54` "\"maker-MakeMapToOrderState\", [context = std::move(context), &environment]() mutable {" — `subject:b6ded1a18731 rule:4ae6812ec23a`
