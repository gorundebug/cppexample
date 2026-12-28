# Review: InvokeAnalyticsSubstream

| Field | Value |
|-------|-------|
| Task | `task-substreamanalytics.InvokeAnalyticsSubstream.md` |
| Subject | `analyticsservice/internal/functions/substreamanalytics/invoke_analytics_substream.hpp` |
| Identity | `analyticsservice/cppUserver/substreamanalytics/InvokeAnalyticsSubstream/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/substreamanalytics/invoke_analytics_substream.hpp:81` "if (!substream) {" / `analyticsservice/internal/functions/substreamanalytics/invoke_analytics_substream.hpp:66` "MakeInvokeAnalyticsSubstream(" / `analyticsservice/internal/app/service.cpp:17` "InvokeAnalyticsSubstreamDependencies dependencies{" / `analyticsservice/internal/app/service.cpp:19` "MakeInvokeAnalyticsSubstream(" — `subject:e00f0564fd41 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/substreamanalytics/invoke_analytics_substream.hpp:66` "MakeInvokeAnalyticsSubstream(" / `analyticsservice/internal/app/service.cpp:17` "InvokeAnalyticsSubstreamDependencies dependencies{" / `analyticsservice/internal/app/service.cpp:19` "MakeInvokeAnalyticsSubstream(" — `subject:e00f0564fd41 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/internal/functions/substreamanalytics/invoke_analytics_substream.hpp:44` "substream_->consume(" / `analyticsservice/internal/functions/substreamanalytics/invoke_analytics_substream.hpp:49` "out.out(std::move(result_context), result);" — "Nothing described is missing: the returned result is emitted. Not mentioned: a failed call stops the request with its cause." — `subject:3f7508db0f2e rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/internal/functions/substreamanalytics/invoke_analytics_substream_test.cpp:61` "EXPECT_THROW(" — "invoke_analytics_substream_test.cpp: updated, current; checks the forwarded value, the returned result and that a failure reaches the caller." — `subject:097f631e2a19 rule:0216d2d38799`
