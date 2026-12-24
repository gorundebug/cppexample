# Review: SubstreamAnalyticsResultSink

| Field | Value |
|-------|-------|
| Task | `task-endpoint.SubstreamAnalyticsResultSink.md` |
| Subject | `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/SubstreamAnalyticsResultSink/sink` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp:53` "inline userver::engine::TaskWithResult<std::unique_ptr<SubstreamAnalyticsResultSink>> MakeSubstreamAnalyticsResultSink(" / `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp:51` "struct SubstreamAnalyticsResultSinkDependencies {};" / `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp:63` "return std::make_unique<SubstreamAnalyticsResultSink>();" — `subject:b91da0a17e03 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp:53` "inline userver::engine::TaskWithResult<std::unique_ptr<SubstreamAnalyticsResultSink>> MakeSubstreamAnalyticsResultSink(" / `analyticsservice/internal/app/makers.generated.cpp:274` "return functions::MakeSubstreamAnalyticsResultSink(std::move(context), config, environment, nullptr);" — `subject:b91da0a17e03 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp:58` "return userver::utils::Async(" / `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp:59` "\"make-substream_analytics_result_sink\", [context = std::move(context), &environment]() mutable {" — `subject:ec42c75c3524 rule:4ae6812ec23a`
