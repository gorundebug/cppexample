# Review: ProcessOrderItems

| Field | Value |
|-------|-------|
| Task | `task-order.ProcessOrderItems.md` |
| Subject | `orderservice/internal/functions/order/process_order_items.hpp` |
| Identity | `orderservice/cppUserver/order/ProcessOrderItems/operator` |

- [x] SA-MAKER-003 — ok — `orderservice/internal/functions/order/process_order_items.hpp:43` "inline userver::engine::TaskWithResult<std::unique_ptr<ProcessOrderItems>> MakeProcessOrderItems(" / `orderservice/internal/functions/order/process_order_items.hpp:41` "struct ProcessOrderItemsDependencies {};" / `orderservice/internal/functions/order/process_order_items.hpp:51` "return std::make_unique<ProcessOrderItems>();" — `subject:2ccc9cec1caf rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/internal/functions/order/process_order_items.hpp:43` "inline userver::engine::TaskWithResult<std::unique_ptr<ProcessOrderItems>> MakeProcessOrderItems(" / `orderservice/internal/app/makers.generated.cpp:78` "return functions::MakeProcessOrderItems(std::move(context), config, environment, nullptr);" — `subject:2ccc9cec1caf rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `orderservice/internal/functions/order/process_order_items.hpp:48` "return userver::utils::Async(" / `orderservice/internal/functions/order/process_order_items.hpp:49` "\"maker-MakeProcessOrderItems\", [context = std::move(context), &environment]() mutable {" — `subject:eeb4a889f482 rule:4ae6812ec23a`
