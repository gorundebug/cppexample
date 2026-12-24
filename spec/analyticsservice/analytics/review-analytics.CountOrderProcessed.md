# Review: CountOrderProcessed

| Field | Value |
|-------|-------|
| Task | `task-analytics.CountOrderProcessed.md` |
| Subject | `analyticsservice/internal/functions/analytics/count_order_processed.hpp` |
| Identity | `analyticsservice/cppUserver/analytics/CountOrderProcessed/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/analytics/count_order_processed.hpp:52` "inline userver::engine::TaskWithResult<std::unique_ptr<CountOrderProcessed>> MakeCountOrderProcessed(" / `analyticsservice/internal/functions/analytics/count_order_processed.hpp:50` "struct CountOrderProcessedDependencies {};" / `analyticsservice/internal/functions/analytics/count_order_processed.hpp:61` "return std::make_unique<CountOrderProcessed>(" — `subject:86c5100a1323 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/analytics/count_order_processed.hpp:52` "inline userver::engine::TaskWithResult<std::unique_ptr<CountOrderProcessed>> MakeCountOrderProcessed(" / `analyticsservice/internal/app/makers.generated.cpp:130` "return functions::MakeCountOrderProcessed(std::move(context), config, environment, nullptr);" — `subject:86c5100a1323 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/analytics/count_order_processed.hpp:57` "return userver::utils::Async(" / `analyticsservice/internal/functions/analytics/count_order_processed.hpp:58` "\"maker-MakeCountOrderProcessed\", [context = std::move(context), &environment]() mutable {" — `subject:0281e73f7b8d rule:4ae6812ec23a`
