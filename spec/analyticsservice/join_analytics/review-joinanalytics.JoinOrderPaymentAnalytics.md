# Review: JoinOrderPaymentAnalytics

| Field | Value |
|-------|-------|
| Task | `task-joinanalytics.JoinOrderPaymentAnalytics.md` |
| Subject | `analyticsservice/internal/functions/joinanalytics/join_order_payment_analytics.hpp` |
| Identity | `analyticsservice/cppUserver/joinanalytics/JoinOrderPaymentAnalytics/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/joinanalytics/join_order_payment_analytics.hpp:50` "inline userver::engine::TaskWithResult<std::unique_ptr<JoinOrderPaymentAnalytics>> MakeJoinOrderPaymentAnalytics(" / `analyticsservice/internal/functions/joinanalytics/join_order_payment_analytics.hpp:48` "struct JoinOrderPaymentAnalyticsDependencies {};" / `analyticsservice/internal/functions/joinanalytics/join_order_payment_analytics.hpp:60` "return std::make_unique<JoinOrderPaymentAnalytics>();" — `subject:392b6afafaeb rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/joinanalytics/join_order_payment_analytics.hpp:50` "inline userver::engine::TaskWithResult<std::unique_ptr<JoinOrderPaymentAnalytics>> MakeJoinOrderPaymentAnalytics(" / `analyticsservice/internal/app/makers.generated.cpp:157` "return functions::MakeJoinOrderPaymentAnalytics(std::move(context), config, environment, nullptr);" — `subject:392b6afafaeb rule:dbc8eaff63e2`
