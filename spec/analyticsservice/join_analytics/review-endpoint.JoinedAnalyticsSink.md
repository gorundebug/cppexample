# Review: JoinedAnalyticsSink

| Field | Value |
|-------|-------|
| Task | `task-endpoint.JoinedAnalyticsSink.md` |
| Subject | `analyticsservice/internal/functions/endpoint/joined_analytics_sink.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/JoinedAnalyticsSink/sink` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/joined_analytics_sink.hpp:47` "struct JoinedAnalyticsSinkDependencies {};" / `analyticsservice/internal/functions/endpoint/joined_analytics_sink.hpp:62` "return std::make_unique<JoinedAnalyticsSink>();" / `analyticsservice/internal/functions/endpoint/joined_analytics_sink.hpp:50` "MakeJoinedAnalyticsSink(" — `subject:2d7f47266c69 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/joined_analytics_sink.hpp:50` "MakeJoinedAnalyticsSink(" / `analyticsservice/internal/app/makers.generated.cpp:424` "MakeJoinedAnalyticsSink(" — `subject:2d7f47266c69 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/internal/functions/endpoint/joined_analytics_sink.hpp:38` "value.total != expected" — "Nothing described is missing: any other result returns an error." — `subject:1c2b2d2dc847 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/internal/functions/endpoint/joined_analytics_sink_test.cpp:19` "EXPECT_THROW(" — "joined_analytics_sink_test.cpp: unchanged and current; checks the accepted result and the rejection of a wrong one." — `subject:55edafcfd1f1 rule:0216d2d38799`
