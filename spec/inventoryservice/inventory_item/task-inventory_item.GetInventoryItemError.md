# Task: `GetInventoryItemError`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `map` |
| File | `inventoryservice/internal/functions/inventory_item/get_inventory_item_error.hpp` |
| Test | `inventoryservice/internal/functions/inventory_item/get_inventory_item_error_test.cpp` |
| Service | `Inventory Service` |


## Behaviour

When inventory processing fails, return an OUT_OF_STOCK result with the available quantity reported by the inventory check.
Preserve the order and item identity, requested quantity, unit price, and failure message.





## Stream types
- Input: `InventoryFailure` — `inventoryservice/internal/types/inventory_failure.hpp`
- Output: `OrderItemResult` — `model_cpp/include/example/model/types/order_item_result.hpp`

## Checklist

- [x] Read `servicegen://semantics/operator-selection` for the `map` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `C++/userver` section
- [x] Open `inventoryservice/internal/functions/inventory_item/get_inventory_item_error.hpp` and preserve its generated contract
- [x] Inspect input type `InventoryFailure` in `inventoryservice/internal/types/inventory_failure.hpp`
- [x] Inspect output type `OrderItemResult` in `model_cpp/include/example/model/types/order_item_result.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `./scripts/test.generated.sh`
- [x] Implement meaningful assertions in `inventoryservice/internal/functions/inventory_item/get_inventory_item_error_test.cpp`
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task inventoryservice/cppUserver/inventoryItem/GetInventoryItemError/operator"` and record answers through the checker (task ledger `review-inventory_item.GetInventoryItemError.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] inventoryservice/inventory_item/task-inventory_item.GetInventoryItemError.md — GetInventoryItemError — C++/userver — done`