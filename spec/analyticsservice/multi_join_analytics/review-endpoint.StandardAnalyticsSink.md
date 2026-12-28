# Review: StandardAnalyticsSink

| Field | Value |
|-------|-------|
| Task | `task-endpoint.StandardAnalyticsSink.md` |
| Subject | `analyticsservice/internal/functions/endpoint/standard_analytics_sink.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/StandardAnalyticsSink/sink` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/standard_analytics_sink.hpp:44` "struct StandardAnalyticsSinkDependencies {};" / `analyticsservice/internal/functions/endpoint/standard_analytics_sink.hpp:60` "return std::make_unique<StandardAnalyticsSink>();" / `analyticsservice/internal/functions/endpoint/standard_analytics_sink.hpp:47` "MakeStandardAnalyticsSink(" — `subject:31563c99b34e rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/standard_analytics_sink.hpp:47` "MakeStandardAnalyticsSink(" / `analyticsservice/internal/app/makers.generated.cpp:440` "MakeStandardAnalyticsSink(" — `subject:31563c99b34e rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/internal/functions/endpoint/standard_analytics_sink.hpp:35` "value.total != 6" — "Nothing described is missing: any other result returns an error. Not mentioned: the kind of the result is checked too." — `subject:6096c39a60ae rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/internal/functions/endpoint/standard_analytics_sink_test.cpp:16` "EXPECT_THROW(" — "standard_analytics_sink_test.cpp: unchanged and current; checks the accepted result and the rejection of a wrong one." — `subject:6df04a79dd85 rule:0216d2d38799`
