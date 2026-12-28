# Review: SubstreamAnalyticsResultSink

| Field | Value |
|-------|-------|
| Task | `task-endpoint.SubstreamAnalyticsResultSink.md` |
| Subject | `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/SubstreamAnalyticsResultSink/sink` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp:45` "struct SubstreamAnalyticsResultSinkDependencies {};" / `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp:62` "return std::make_unique<SubstreamAnalyticsResultSink>();" / `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp:49` "MakeSubstreamAnalyticsResultSink(" — `subject:3b0b85cd1ae7 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp:49` "MakeSubstreamAnalyticsResultSink(" / `analyticsservice/internal/app/makers.generated.cpp:456` "MakeSubstreamAnalyticsResultSink(" — `subject:3b0b85cd1ae7 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp:35` "value.total != 14" — "Nothing described is missing: any other result returns an error. Not mentioned: the kind of the result is checked too." — `subject:53fb6de7fe01 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink_test.cpp:17` "EXPECT_THROW(" — "substream_analytics_result_sink_test.cpp: unchanged and current; checks the accepted result and the rejection of a wrong one." — `subject:425682404155 rule:0216d2d38799`
