# Review: ProcessOrderSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.ProcessOrderSource.md` |
| Subject | `orderservice/internal/functions/endpoint/process_order_source.hpp` |
| Identity | `orderservice/cppUserver/endpoint/ProcessOrderSource/source` |

- [x] SA-MAKER-003 — ok — `orderservice/internal/functions/endpoint/process_order_source.hpp:297` "inline userver::engine::TaskWithResult<std::unique_ptr<ProcessOrderSource>> MakeProcessOrderSource(" / `orderservice/internal/functions/endpoint/process_order_source.hpp:295` "struct ProcessOrderSourceDependencies {};" / `orderservice/internal/functions/endpoint/process_order_source.hpp:305` "return std::make_unique<ProcessOrderSource>();" — `subject:f4884319a036 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/internal/functions/endpoint/process_order_source.hpp:297` "inline userver::engine::TaskWithResult<std::unique_ptr<ProcessOrderSource>> MakeProcessOrderSource(" / `orderservice/internal/app/makers.generated.cpp:60` "return functions::MakeProcessOrderSource(std::move(context), config, environment, nullptr);" — `subject:f4884319a036 rule:dbc8eaff63e2`
