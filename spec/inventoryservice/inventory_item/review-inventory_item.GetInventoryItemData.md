# Review: GetInventoryItemData

| Field | Value |
|-------|-------|
| Task | `task-inventory_item.GetInventoryItemData.md` |
| Subject | `inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp` |
| Identity | `inventoryservice/cppUserver/inventoryItem/GetInventoryItemData/operator` |

- [x] SA-MAKER-003 — ok — `inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp:94` "struct GetInventoryItemDataDependencies {};" / `inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp:108` "return std::make_unique<GetInventoryItemData>();" / `inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp:97` "MakeGetInventoryItemData(" — `subject:0f5d7f1c8cd1 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp:97` "MakeGetInventoryItemData(" / `inventoryservice/internal/app/makers.generated.cpp:33` "MakeGetInventoryItemData(" — `subject:0f5d7f1c8cd1 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp:56` "compare_exchange_weak(" / `inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp:40` "{\"SKU-003\"," — "Nothing described is missing: the reservation is atomic, both outcomes carry the described quantity and the initial stock matches. A shortage leaves through the error output and GetInventoryItemError turns it into the final result." — `subject:7469e19883b3 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `inventoryservice/internal/functions/inventory_item/get_inventory_item_data_test.cpp:137` "accepted.load(), 10);" — "get_inventory_item_data_test.cpp: updated, current; checks both outcomes, the initial stock and that concurrent orders do not overdraw it." — `subject:3a6714611629 rule:0216d2d38799`
