# Review: ProcessOrderItemSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.ProcessOrderItemSource.md` |
| Subject | `inventoryservice/internal/functions/endpoint/process_order_item_source.hpp` |
| Identity | `inventoryservice/cppUserver/endpoint/ProcessOrderItemSource/source` |

- [x] SA-MAKER-003 — ok — `inventoryservice/internal/functions/endpoint/process_order_item_source.hpp:83` "inline userver::engine::TaskWithResult<std::unique_ptr<ProcessOrderItemSource>> MakeProcessOrderItemSource(" / `inventoryservice/internal/functions/endpoint/process_order_item_source.hpp:81` "struct ProcessOrderItemSourceDependencies {};" / `inventoryservice/internal/functions/endpoint/process_order_item_source.hpp:91` "return std::make_unique<ProcessOrderItemSource>();" — `subject:53f728ec849e rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `inventoryservice/internal/functions/endpoint/process_order_item_source.hpp:83` "inline userver::engine::TaskWithResult<std::unique_ptr<ProcessOrderItemSource>> MakeProcessOrderItemSource(" / `inventoryservice/internal/app/makers.generated.cpp:44` "return functions::MakeProcessOrderItemSource(std::move(context), config, environment, nullptr);" — `subject:53f728ec849e rule:dbc8eaff63e2`
