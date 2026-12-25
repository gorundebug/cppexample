# Review: CountOrderProcessed

| Field | Value |
|-------|-------|
| Task | `task-analytics.CountOrderProcessed.md` |
| Subject | `analyticsservice/internal/functions/analytics/count_order_processed.hpp` |
| Identity | `analyticsservice/cppUserver/analytics/CountOrderProcessed/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/analytics/count_order_processed.hpp:70` "inline userver::engine::TaskWithResult<std::unique_ptr<CountOrderProcessed>> MakeCountOrderProcessed(" / `analyticsservice/internal/functions/analytics/count_order_processed.hpp:68` "struct CountOrderProcessedDependencies {};" / `analyticsservice/internal/functions/analytics/count_order_processed.hpp:79` "return std::make_unique<CountOrderProcessed>(" — `subject:a3f077ed79d4 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/analytics/count_order_processed.hpp:70` "inline userver::engine::TaskWithResult<std::unique_ptr<CountOrderProcessed>> MakeCountOrderProcessed(" / `analyticsservice/internal/app/makers.generated.cpp:130` "return functions::MakeCountOrderProcessed(std::move(context), config, environment, nullptr);" — `subject:a3f077ed79d4 rule:dbc8eaff63e2`
