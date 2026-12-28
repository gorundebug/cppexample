# Task: `GetInventoryItemData`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `process` |
| File | `inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp` |
| Test | `inventoryservice/internal/functions/inventory_item/get_inventory_item_data_test.cpp` |
| Service | `Inventory Service` |


## Behaviour

Reserve the requested quantity without allowing concurrent orders to overdraw stock.
On success, return CONFIRMED with the requested quantity available. Otherwise return OUT_OF_STOCK with the current available quantity.
Preserve the order and item identity, requested quantity, and unit price.
The example starts with SKU-001: 100, SKU-002: 50, and SKU-003: 25.





## Stream types
- Input: `OrderItem` — `model_cpp/include/example/model/types/order_item.hpp`
- Output: `OrderItemResult` — `model_cpp/include/example/model/types/order_item_result.hpp`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `process` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `C++/userver` section
- [x] Open `inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp` and preserve its generated contract
- [x] Inspect input type `OrderItem` in `model_cpp/include/example/model/types/order_item.hpp`
- [x] Inspect output type `OrderItemResult` in `model_cpp/include/example/model/types/order_item_result.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `inventoryservice/internal/functions/inventory_item/get_inventory_item_data_test.cpp`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task inventoryservice/cppUserver/inventoryItem/GetInventoryItemData/operator"` and record answers through the checker (task ledger `review-inventory_item.GetInventoryItemData.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] inventoryservice/inventory_item/task-inventory_item.GetInventoryItemData.md — GetInventoryItemData — C++/userver — done`