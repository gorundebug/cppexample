# Review: ProcessOrderSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.ProcessOrderSource.md` |
| Subject | `orderservice/internal/functions/endpoint/process_order_source.hpp` |
| Identity | `orderservice/cppUserver/endpoint/ProcessOrderSource/source` |

- [x] SA-MAKER-003 — ok — `orderservice/internal/functions/endpoint/process_order_source.hpp:289` "inline userver::engine::TaskWithResult<std::unique_ptr<ProcessOrderSource>> MakeProcessOrderSource(" / `orderservice/internal/functions/endpoint/process_order_source.hpp:287` "struct ProcessOrderSourceDependencies {};" / `orderservice/internal/functions/endpoint/process_order_source.hpp:297` "return std::make_unique<ProcessOrderSource>();" — `subject:ce8841f7c377 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/internal/functions/endpoint/process_order_source.hpp:289` "inline userver::engine::TaskWithResult<std::unique_ptr<ProcessOrderSource>> MakeProcessOrderSource(" / `orderservice/internal/app/makers.generated.cpp:60` "return functions::MakeProcessOrderSource(std::move(context), config, environment, nullptr);" — `subject:ce8841f7c377 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `orderservice/internal/functions/endpoint/process_order_source.hpp:294` "return userver::utils::Async(" / `orderservice/internal/functions/endpoint/process_order_source.hpp:295` "\"maker-MakeProcessOrderSource\", [context = std::move(context), &environment]() mutable {" — `subject:8e1452ed31da rule:4ae6812ec23a`
