# Review: review

- [x] SA-GRAPH-002 — `analyticsService/invokeSubstreamAnalytics` — ok — `graph/example.generated.yaml:676` "invokeSubstreamAnalytics:" / `graph/example.generated.yaml:685` "type: Map" / `graph/example.generated.yaml:684` "source: substreamAnalyticsInput" — `subject:e9bec5673719 rule:2e78dd3a737a`
- [x] SA-LIFECYCLE-003 — `analyticsService/invokeSubstreamAnalytics/substreamAnalyticsInput` — ok — `graph/example.generated.yaml:690` "type: Input" / `analyticsservice/internal/functions/endpoint/substream_analytics_input_source.hpp:37` "void stop(servicelib::Context) override {}" — `subject:39a595571e36 rule:ee358bb03985`
- [x] SA-LIFECYCLE-003 — `analyticsService/invokeSubstreamAnalytics/writeSubstreamAnalytics` — ok — `graph/example.generated.yaml:696` "type: Sink" / `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp:46` "void endRequest(" — `subject:6d9ea9fc28e8 rule:ee358bb03985`
