# Review: HighValueAnalyticsSink

| Field | Value |
|-------|-------|
| Task | `task-endpoint.HighValueAnalyticsSink.md` |
| Subject | `analyticsservice/internal/functions/endpoint/high_value_analytics_sink.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/HighValueAnalyticsSink/sink` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/high_value_analytics_sink.hpp:45` "struct HighValueAnalyticsSinkDependencies {};" / `analyticsservice/internal/functions/endpoint/high_value_analytics_sink.hpp:61` "return std::make_unique<HighValueAnalyticsSink>();" / `analyticsservice/internal/functions/endpoint/high_value_analytics_sink.hpp:48` "MakeHighValueAnalyticsSink(" — `subject:b7c6988c9cd0 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/high_value_analytics_sink.hpp:48` "MakeHighValueAnalyticsSink(" / `analyticsservice/internal/app/makers.generated.cpp:408` "MakeHighValueAnalyticsSink(" — `subject:b7c6988c9cd0 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/internal/functions/endpoint/high_value_analytics_sink.hpp:35` "value.total != 60" — "Nothing described is missing: any other result returns an error. Not mentioned: the kind of the result is checked too." — `subject:91ca57c211c4 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/internal/functions/endpoint/high_value_analytics_sink_test.cpp:16` "EXPECT_THROW(" — "high_value_analytics_sink_test.cpp: unchanged and current; checks the accepted result and the rejection of a wrong one." — `subject:a174406e711e rule:0216d2d38799`
