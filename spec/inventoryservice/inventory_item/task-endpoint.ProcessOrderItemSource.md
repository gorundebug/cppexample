# Task: `ProcessOrderItemSource`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `grpc-source` |
| File | `inventoryservice/internal/functions/endpoint/process_order_item_source.hpp` |
| Test | `inventoryservice/internal/functions/endpoint/process_order_item_source_test.cpp` |
| Service | `Inventory Service` |


## Behaviour

Reserve inventory for one order item using its order ID, item ID, SKU, and quantity.
Return the available quantity, reservation outcome, and status. The caller combines this response with the original identity, requested quantity, and unit price.
If the inventory call fails, the caller returns a non-reserved PROCESSING_ERROR result with the failure message.




## External contract

| Field | Value |
|-------|-------|
| Format | `proto` |
| Request | `::inventoryserviceapi::processorderitem::ProcessOrderItemRequest` |
| Response | `::inventoryserviceapi::processorderitem::ProcessOrderItemResponse` |



## Call example

Complete this command so that it can be copied and run from the project root while the project is running.
Replace `TODO_REQUEST` and every `{parameter}` with valid values, run the command and
replace `TODO_RESPONSE` with the response you received.

```bash
grpcurl -plaintext \
  -import-path 'inventory_service_api' -proto 'proto/inventoryserviceapi/inventoryserviceapi.generated.proto' \
  -d '{"order_id":"order-1","item_id":"item-1","sku":"SKU-001","quantity":2}' \
  'localhost:9202' 'inventoryserviceapi.InventoryServiceApi/ProcessOrderItem'
```

Response:

```text
{
  "availableQty": 2,
  "reserved": true,
  "status": "CONFIRMED"
}
```

## Stream types
- Emits into graph: `OrderItem` — `model_cpp/include/example/model/types/order_item.hpp`
- Receives graph result: `OrderItemResult` — `model_cpp/include/example/model/types/order_item_result.hpp`

## Checklist

- [x] Read `servicegen://authoring/endpoint-handlers` for the `grpc-source` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `C++/userver` section
- [x] Open `inventoryservice/internal/functions/endpoint/process_order_item_source.hpp` and preserve its generated contract
- [x] Inspect emitted message type `OrderItem` in `model_cpp/include/example/model/types/order_item.hpp`
- [x] Inspect graph result type `OrderItemResult` in `model_cpp/include/example/model/types/order_item_result.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `inventoryservice/internal/functions/endpoint/process_order_item_source_test.cpp`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Verify the endpoint/result lifecycle, including completion and error paths
- [x] Start the project, run the command from `Call example` and record the response there
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task inventoryservice/cppUserver/endpoint/ProcessOrderItemSource/source"` and record answers through the checker (task ledger `review-endpoint.ProcessOrderItemSource.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] inventoryservice/inventory_item/task-endpoint.ProcessOrderItemSource.md — ProcessOrderItemSource — C++/userver — done`