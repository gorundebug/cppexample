# Review: ProcessOrderItemSink

| Field | Value |
|-------|-------|
| Task | `task-endpoint.ProcessOrderItemSink.md` |
| Subject | `orderservice/internal/functions/endpoint/process_order_item_sink.hpp` |
| Identity | `orderservice/cppUserver/endpoint/ProcessOrderItemSink/sink` |

- [x] SA-MAKER-003 — ok — `orderservice/internal/functions/endpoint/process_order_item_sink.hpp:111` "inline userver::engine::TaskWithResult<std::unique_ptr<ProcessOrderItemSink>> MakeProcessOrderItemSink(" / `orderservice/internal/functions/endpoint/process_order_item_sink.hpp:109` "struct ProcessOrderItemSinkDependencies {};" / `orderservice/internal/functions/endpoint/process_order_item_sink.hpp:119` "return std::make_unique<ProcessOrderItemSink>();" — `subject:773267210943 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/internal/functions/endpoint/process_order_item_sink.hpp:111` "inline userver::engine::TaskWithResult<std::unique_ptr<ProcessOrderItemSink>> MakeProcessOrderItemSink(" / `orderservice/internal/app/makers.generated.cpp:69` "return functions::MakeProcessOrderItemSink(std::move(context), config, environment, nullptr);" — `subject:773267210943 rule:dbc8eaff63e2`
