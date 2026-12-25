# Review: JoinedAnalyticsSink

| Field | Value |
|-------|-------|
| Task | `task-endpoint.JoinedAnalyticsSink.md` |
| Subject | `analyticsservice/internal/functions/endpoint/joined_analytics_sink.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/JoinedAnalyticsSink/sink` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/joined_analytics_sink.hpp:54` "inline userver::engine::TaskWithResult<std::unique_ptr<JoinedAnalyticsSink>> MakeJoinedAnalyticsSink(" / `analyticsservice/internal/functions/endpoint/joined_analytics_sink.hpp:52` "struct JoinedAnalyticsSinkDependencies {};" / `analyticsservice/internal/functions/endpoint/joined_analytics_sink.hpp:64` "return std::make_unique<JoinedAnalyticsSink>();" — `subject:61964bccf134 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/joined_analytics_sink.hpp:54` "inline userver::engine::TaskWithResult<std::unique_ptr<JoinedAnalyticsSink>> MakeJoinedAnalyticsSink(" / `analyticsservice/internal/app/makers.generated.cpp:256` "return functions::MakeJoinedAnalyticsSink(std::move(context), config, environment, nullptr);" — `subject:61964bccf134 rule:dbc8eaff63e2`
