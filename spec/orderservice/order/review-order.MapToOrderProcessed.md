# Review: MapToOrderProcessed

| Field | Value |
|-------|-------|
| Task | `task-order.MapToOrderProcessed.md` |
| Subject | `orderservice/internal/functions/order/map_to_order_processed.hpp` |
| Identity | `orderservice/cppUserver/order/MapToOrderProcessed/operator` |

- [x] SA-MAKER-003 — ok — `orderservice/internal/functions/order/map_to_order_processed.hpp:61` "inline userver::engine::TaskWithResult<std::unique_ptr<MapToOrderProcessed>> MakeMapToOrderProcessed(" / `orderservice/internal/functions/order/map_to_order_processed.hpp:59` "struct MapToOrderProcessedDependencies {};" / `orderservice/internal/functions/order/map_to_order_processed.hpp:71` "return std::make_unique<MapToOrderProcessed>();" — `subject:fb734f33d633 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/internal/functions/order/map_to_order_processed.hpp:61` "inline userver::engine::TaskWithResult<std::unique_ptr<MapToOrderProcessed>> MakeMapToOrderProcessed(" / `orderservice/internal/app/makers.generated.cpp:42` "return functions::MakeMapToOrderProcessed(std::move(context), config, environment, nullptr);" — `subject:fb734f33d633 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `orderservice/internal/functions/order/map_to_order_processed.hpp:66` "return userver::utils::Async(" / `orderservice/internal/functions/order/map_to_order_processed.hpp:67` "\"maker-MakeMapToOrderProcessed\", [context = std::move(context), &environment]() mutable {" — `subject:e688b026661f rule:4ae6812ec23a`
