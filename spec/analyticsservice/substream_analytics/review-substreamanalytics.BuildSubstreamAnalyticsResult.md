# Review: BuildSubstreamAnalyticsResult

| Field | Value |
|-------|-------|
| Task | `task-substreamanalytics.BuildSubstreamAnalyticsResult.md` |
| Subject | `analyticsservice/internal/functions/substreamanalytics/build_substream_analytics_result.hpp` |
| Identity | `analyticsservice/cppUserver/substreamanalytics/BuildSubstreamAnalyticsResult/operator` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/substreamanalytics/build_substream_analytics_result.hpp:44` "inline userver::engine::TaskWithResult<std::unique_ptr<BuildSubstreamAnalyticsResult>> MakeBuildSubstreamAnalyticsResult(" / `analyticsservice/internal/functions/substreamanalytics/build_substream_analytics_result.hpp:42` "struct BuildSubstreamAnalyticsResultDependencies {};" / `analyticsservice/internal/functions/substreamanalytics/build_substream_analytics_result.hpp:54` "return std::make_unique<BuildSubstreamAnalyticsResult>();" — `subject:b851a62c6245 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/substreamanalytics/build_substream_analytics_result.hpp:44` "inline userver::engine::TaskWithResult<std::unique_ptr<BuildSubstreamAnalyticsResult>> MakeBuildSubstreamAnalyticsResult(" / `analyticsservice/internal/app/makers.generated.cpp:94` "return functions::MakeBuildSubstreamAnalyticsResult(std::move(context), config, environment, nullptr);" — `subject:b851a62c6245 rule:dbc8eaff63e2`
- [x] SA-CONTEXT-002 — ok — `analyticsservice/internal/functions/substreamanalytics/build_substream_analytics_result.hpp:49` "return userver::utils::Async(" / `analyticsservice/internal/functions/substreamanalytics/build_substream_analytics_result.hpp:50` "\"make-build_substream_analytics_result\", [context = std::move(context), &environment]() mutable {" — `subject:ddbcd89c7c7c rule:4ae6812ec23a`
