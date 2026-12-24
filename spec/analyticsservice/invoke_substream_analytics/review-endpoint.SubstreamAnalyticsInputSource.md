# Review: SubstreamAnalyticsInputSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.SubstreamAnalyticsInputSource.md` |
| Subject | `analyticsservice/internal/functions/endpoint/substream_analytics_input_source.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/SubstreamAnalyticsInputSource/source` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/substream_analytics_input_source.hpp:67` "inline userver::engine::TaskWithResult<std::unique_ptr<SubstreamAnalyticsInputSource>> MakeSubstreamAnalyticsInputSource(" / `analyticsservice/internal/functions/endpoint/substream_analytics_input_source.hpp:65` "struct SubstreamAnalyticsInputSourceDependencies {};" / `analyticsservice/internal/functions/endpoint/substream_analytics_input_source.hpp:77` "return std::make_unique<SubstreamAnalyticsInputSource>();" — `subject:b0b9a8059249 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/substream_analytics_input_source.hpp:67` "inline userver::engine::TaskWithResult<std::unique_ptr<SubstreamAnalyticsInputSource>> MakeSubstreamAnalyticsInputSource(" / `analyticsservice/internal/app/makers.generated.cpp:229` "return functions::MakeSubstreamAnalyticsInputSource(std::move(context), config, environment, nullptr);" — `subject:b0b9a8059249 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/endpoint/substream_analytics_input_source.hpp:72` "return userver::utils::Async(" / `analyticsservice/internal/functions/endpoint/substream_analytics_input_source.hpp:73` "\"make-substream_analytics_input_source\", [context = std::move(context), &environment]() mutable {" — `subject:747f9b851b69 rule:4ae6812ec23a`
