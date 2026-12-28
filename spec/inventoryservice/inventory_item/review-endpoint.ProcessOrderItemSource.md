# Review: ProcessOrderItemSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.ProcessOrderItemSource.md` |
| Subject | `inventoryservice/internal/functions/endpoint/process_order_item_source.hpp` |
| Identity | `inventoryservice/cppUserver/endpoint/ProcessOrderItemSource/source` |

- [x] SA-MAKER-003 — ok — `inventoryservice/internal/functions/endpoint/process_order_item_source.hpp:89` "struct ProcessOrderItemSourceDependencies {};" / `inventoryservice/internal/functions/endpoint/process_order_item_source.hpp:104` "return std::make_unique<ProcessOrderItemSource>();" / `inventoryservice/internal/functions/endpoint/process_order_item_source.hpp:92` "MakeProcessOrderItemSource(" — `subject:ee77227c7f6a rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `inventoryservice/internal/functions/endpoint/process_order_item_source.hpp:92` "MakeProcessOrderItemSource(" / `inventoryservice/internal/app/makers.generated.cpp:65` "MakeProcessOrderItemSource(" — `subject:ee77227c7f6a rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `inventoryservice/internal/functions/endpoint/process_order_item_source.hpp:68` "request.quantity()," / `inventoryservice/internal/functions/endpoint/process_order_item_source.hpp:57` "response.set_available_qty(result.available_qty);" — "Nothing described is missing: the four request fields enter the graph and the three response fields are returned. Statements about the caller belong to ProcessOrderItemSink." — `subject:c8d3a2a5cc98 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `inventoryservice/internal/functions/endpoint/process_order_item_source_test.cpp:104` "EXPECT_THROW(" — "process_order_item_source_test.cpp: unchanged and current; checks the request fields, both outcomes of the response and the failed request." — `subject:8d701e9a132a rule:0216d2d38799`
