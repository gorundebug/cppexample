# Task: `ProcessOrderSource`

> Rules: [`spec/rules.md`](../../rules.md)

Paths and commands below are relative to the generated project root.

| Field | Value |
|-------|-------|
| Language | `C++/userver` |
| Kind | `http-source` |
| File | `orderservice/internal/functions/endpoint/process_order_source.hpp` |
| Test | `orderservice/internal/functions/endpoint/process_order_source_test.cpp` |
| Service | `Order Service` |


## Behaviour

Accept orders with at least one item, unique nonempty item IDs and positive quantities; reject malformed or invalid requests as client errors.
Redact internal failure details in public item responses.
Reuse X-Request-ID when supplied, otherwise generate an order ID. Preserve customer, item, price, and X-Trace data, and limit processing to five seconds.
Return one response per order. When all items finish, use CONFIRMED only if every item was reserved; otherwise use PARTIALLY_CONFIRMED. If the deadline wins, return TIMED_OUT with the item results received so far.
Calculate the total from processed item prices, falling back to the submitted total when no item result arrived, and include individual item failures in the response.




## External contract

| Field | Value |
|-------|-------|
| Format | `openapi` |
| Request | `handlers::order_service_api::processorder::Request` |
| Response | `handlers::order_service_api::processorder::Response` |



## Call example

Complete this command so that it can be copied and run from the project root while the project is running.
Replace `TODO_REQUEST` and every `{parameter}` with valid values, run the command and
replace `TODO_RESPONSE` with the response you received.

```bash
curl --fail-with-body -sS -X POST 'http://localhost:9091/v1/processorder' \
  -H 'Content-Type: application/json' \
  -d '{"customer_id":"customer-1","items":[{"item_id":"item-1","sku":"SKU-001","quantity":2,"unit_price":799.0}]}'
```

Response:

```text
{"order_id":"01a2be26b0a47760b932afce147bb0f9","status":"CONFIRMED","total_amount":1598.0,"processed_at":"2026-12-28T19:35:36Z","confirmed_items":[{"item_id":"item-1","sku":"SKU-001","available_qty":2,"reserved":true,"status":"CONFIRMED"}]}
```

## Stream types
- Emits into graph: `Order` — `orderservice/internal/types/order.hpp`
- Receives graph result: `OrderState` — `orderservice/internal/types/order_state.hpp`

## Checklist

- [x] Read `servicegen://authoring/endpoint-handlers` for the `http-source` task before implementation
- [x] Read [`spec/rules.md`](../../rules.md), especially the `C++/userver` section
- [x] Open `orderservice/internal/functions/endpoint/process_order_source.hpp` and preserve its generated contract
- [x] Inspect emitted message type `Order` in `orderservice/internal/types/order.hpp`
- [x] Inspect graph result type `OrderState` in `orderservice/internal/types/order_state.hpp`
- [x] Implement the C++ function object without retaining borrowed payload/context references
- [x] Run `make test`
- [x] Find the existing tests of this function and of the code you change; update those whose behaviour changed and delete those of removed behaviour
- [x] Implement meaningful assertions in `orderservice/internal/functions/endpoint/process_order_source_test.cpp`; create another test file only when no existing one fits
- [x] If the function works with a database, broker, storage or another service, cover that with an integration test and run `make integration-test`
- [x] Verify the endpoint/result lifecycle, including completion and error paths
- [x] Start the project, run the command from `Call example` and record the response there
- [x] Re-read this checklist
- [x] Answer the current review units via `make architecture-check ARCHITECTURE_CHECK_ARGS="--review-queue --task orderservice/cppUserver/endpoint/ProcessOrderSource/source"` and record answers through the checker (task ledger `review-endpoint.ProcessOrderSource.md`, model ledgers per subject)
- [x] Append to `spec/progress.md`: `- [x] orderservice/order/task-endpoint.ProcessOrderSource.md — ProcessOrderSource — C++/userver — done`