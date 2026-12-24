# Review: GetInventoryItemError

| Field | Value |
|-------|-------|
| Task | `task-inventory_item.GetInventoryItemError.md` |
| Subject | `inventoryservice/internal/functions/inventory_item/get_inventory_item_error.hpp` |
| Identity | `inventoryservice/cppUserver/inventoryItem/GetInventoryItemError/operator` |

- [x] SA-MAKER-003 — ok — `inventoryservice/internal/functions/inventory_item/get_inventory_item_error.hpp:46` "inline userver::engine::TaskWithResult<std::unique_ptr<GetInventoryItemError>> MakeGetInventoryItemError(" / `inventoryservice/internal/functions/inventory_item/get_inventory_item_error.hpp:44` "struct GetInventoryItemErrorDependencies {};" / `inventoryservice/internal/functions/inventory_item/get_inventory_item_error.hpp:56` "return std::make_unique<GetInventoryItemError>();" — `subject:4109d2224c4d rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `inventoryservice/internal/functions/inventory_item/get_inventory_item_error.hpp:46` "inline userver::engine::TaskWithResult<std::unique_ptr<GetInventoryItemError>> MakeGetInventoryItemError(" / `inventoryservice/internal/app/makers.generated.cpp:35` "return functions::MakeGetInventoryItemError(std::move(context), config, environment, nullptr);" — `subject:4109d2224c4d rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `inventoryservice/internal/functions/inventory_item/get_inventory_item_error.hpp:51` "return userver::utils::Async(" / `inventoryservice/internal/functions/inventory_item/get_inventory_item_error.hpp:52` "\"make-get_inventory_item_error\", [context = std::move(context), &environment]() mutable {" — `subject:93f8506c7535 rule:4ae6812ec23a`
