# Review: InvokeAnalyticsSubstream

| Field | Value |
|-------|-------|
| Task | `task-substreamanalytics.InvokeAnalyticsSubstream.md` |
| Subject | `analyticsservice/internal/functions/substreamanalytics/invoke_analytics_substream.hpp` |
| Identity | `analyticsservice/cppUserver/substreamanalytics/InvokeAnalyticsSubstream/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/substreamanalytics/invoke_analytics_substream.hpp:61` "inline userver::engine::TaskWithResult<std::unique_ptr<InvokeAnalyticsSubstream>> MakeInvokeAnalyticsSubstream(" / `analyticsservice/internal/functions/substreamanalytics/invoke_analytics_substream.hpp:71` "if (!substream) {" / `analyticsservice/internal/app/service.cpp:15` "const functions::InvokeAnalyticsSubstreamDependencies dependencies{.analyzeAnalyticsSubstream = substream};" / `analyticsservice/internal/app/service.cpp:16` "return functions::MakeInvokeAnalyticsSubstream(std::move(context), config, environment, &dependencies);" — `subject:ea7828707ac3 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/substreamanalytics/invoke_analytics_substream.hpp:61` "inline userver::engine::TaskWithResult<std::unique_ptr<InvokeAnalyticsSubstream>> MakeInvokeAnalyticsSubstream(" / `analyticsservice/internal/app/service.cpp:15` "const functions::InvokeAnalyticsSubstreamDependencies dependencies{.analyzeAnalyticsSubstream = substream};" / `analyticsservice/internal/app/service.cpp:16` "return functions::MakeInvokeAnalyticsSubstream(std::move(context), config, environment, &dependencies);" — `subject:ea7828707ac3 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/substreamanalytics/invoke_analytics_substream.hpp:66` "return userver::utils::Async(" / `analyticsservice/internal/functions/substreamanalytics/invoke_analytics_substream.hpp:67` "\"make-invoke_analytics_substream\", [context = std::move(context), &environment, substream = std::move(substream)]() mutable {" — `subject:2263e101bfab rule:4ae6812ec23a`
