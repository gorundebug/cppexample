# Review: MapToOrderProcessed

| Field | Value |
|-------|-------|
| Task | `task-order.MapToOrderProcessed.md` |
| Subject | `orderservice/internal/functions/order/map_to_order_processed.hpp` |
| Identity | `orderservice/cppUserver/order/MapToOrderProcessed/operator` |

- [x] SA-MAKER-003 — ok — `orderservice/internal/functions/order/map_to_order_processed.hpp:53` "inline userver::engine::TaskWithResult<std::unique_ptr<MapToOrderProcessed>> MakeMapToOrderProcessed(" / `orderservice/internal/functions/order/map_to_order_processed.hpp:51` "struct MapToOrderProcessedDependencies {};" / `orderservice/internal/functions/order/map_to_order_processed.hpp:63` "return std::make_unique<MapToOrderProcessed>();" — `subject:3ea741ea58a4 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/internal/functions/order/map_to_order_processed.hpp:53` "inline userver::engine::TaskWithResult<std::unique_ptr<MapToOrderProcessed>> MakeMapToOrderProcessed(" / `orderservice/internal/app/makers.generated.cpp:42` "return functions::MakeMapToOrderProcessed(std::move(context), config, environment, nullptr);" — `subject:3ea741ea58a4 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `orderservice/internal/functions/order/map_to_order_processed.hpp:58` "return userver::utils::Async(" / `orderservice/internal/functions/order/map_to_order_processed.hpp:59` "\"maker-MakeMapToOrderProcessed\", [context = std::move(context), &environment]() mutable {" — `subject:fc72ad6a932b rule:4ae6812ec23a`
