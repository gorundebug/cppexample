# Review: GetInventoryItemData

| Field | Value |
|-------|-------|
| Task | `task-inventory_item.GetInventoryItemData.md` |
| Subject | `inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp` |
| Identity | `inventoryservice/cppUserver/inventoryItem/GetInventoryItemData/operator` |

- [x] SA-MAKER-003 — ok — `inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp:91` "inline userver::engine::TaskWithResult<std::unique_ptr<GetInventoryItemData>> MakeGetInventoryItemData(" / `inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp:89` "struct GetInventoryItemDataDependencies {};" / `inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp:99` "return std::make_unique<GetInventoryItemData>();" — `subject:977984c981ff rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp:91` "inline userver::engine::TaskWithResult<std::unique_ptr<GetInventoryItemData>> MakeGetInventoryItemData(" / `inventoryservice/internal/app/makers.generated.cpp:26` "return functions::MakeGetInventoryItemData(std::move(context), config, environment, nullptr);" — `subject:977984c981ff rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp:96` "return userver::utils::Async(" / `inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp:97` "\"maker-MakeGetInventoryItemData\", [context = std::move(context), &environment]() mutable {" — `subject:df0211e70412 rule:4ae6812ec23a`
