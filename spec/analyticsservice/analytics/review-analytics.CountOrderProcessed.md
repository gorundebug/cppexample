# Review: CountOrderProcessed

| Field | Value |
|-------|-------|
| Task | `task-analytics.CountOrderProcessed.md` |
| Subject | `analyticsservice/internal/functions/analytics/count_order_processed.hpp` |
| Identity | `analyticsservice/cppUserver/analytics/CountOrderProcessed/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/analytics/count_order_processed.hpp:68` "inline userver::engine::TaskWithResult<std::unique_ptr<CountOrderProcessed>> MakeCountOrderProcessed(" / `analyticsservice/internal/functions/analytics/count_order_processed.hpp:66` "struct CountOrderProcessedDependencies {};" / `analyticsservice/internal/functions/analytics/count_order_processed.hpp:77` "return std::make_unique<CountOrderProcessed>(" — `subject:bb7a0731448c rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/analytics/count_order_processed.hpp:68` "inline userver::engine::TaskWithResult<std::unique_ptr<CountOrderProcessed>> MakeCountOrderProcessed(" / `analyticsservice/internal/app/makers.generated.cpp:130` "return functions::MakeCountOrderProcessed(std::move(context), config, environment, nullptr);" — `subject:bb7a0731448c rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/analytics/count_order_processed.hpp:73` "return userver::utils::Async(" / `analyticsservice/internal/functions/analytics/count_order_processed.hpp:74` "\"maker-MakeCountOrderProcessed\", [context = std::move(context), &environment]() mutable {" — `subject:d9997d1f073c rule:4ae6812ec23a`
