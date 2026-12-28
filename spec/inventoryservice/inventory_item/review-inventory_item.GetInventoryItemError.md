# Review: GetInventoryItemError

| Field | Value |
|-------|-------|
| Task | `task-inventory_item.GetInventoryItemError.md` |
| Subject | `inventoryservice/internal/functions/inventory_item/get_inventory_item_error.hpp` |
| Identity | `inventoryservice/cppUserver/inventoryItem/GetInventoryItemError/operator` |

- [x] SA-MAKER-003 — ok — `inventoryservice/internal/functions/inventory_item/get_inventory_item_error.hpp:49` "struct GetInventoryItemErrorDependencies {};" / `inventoryservice/internal/functions/inventory_item/get_inventory_item_error.hpp:65` "return std::make_unique<GetInventoryItemError>();" / `inventoryservice/internal/functions/inventory_item/get_inventory_item_error.hpp:52` "MakeGetInventoryItemError(" — `subject:c971c4d79982 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `inventoryservice/internal/functions/inventory_item/get_inventory_item_error.hpp:52` "MakeGetInventoryItemError(" / `inventoryservice/internal/app/makers.generated.cpp:49` "MakeGetInventoryItemError(" — `subject:c971c4d79982 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `inventoryservice/internal/functions/inventory_item/get_inventory_item_error.hpp:44` "\"OUT_OF_STOCK\"" / `inventoryservice/internal/functions/inventory_item/get_inventory_item_error.hpp:45` "\"inventory is out of stock\"" — "Nothing described is missing: identity, quantities, price, status and message are filled. The description promised to preserve a failure message that the input does not have; it was corrected in the model." — `subject:8daf70582efb rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `inventoryservice/internal/functions/inventory_item/get_inventory_item_error_test.cpp:36` "EXPECT_EQ(out.value->error, \"inventory is out of stock\");" — "get_inventory_item_error_test.cpp: updated, current; checks identity, quantities, price, status and message." — `subject:488eeda4c374 rule:0216d2d38799`
