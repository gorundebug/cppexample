# Review: review

- [x] SA-GRAPH-002 — `analyticsService/invokeSubstreamAnalytics` — ok — `graph/example.generated.yaml:693` "invokeSubstreamAnalytics:" / `graph/example.generated.yaml:702` "type: Map" / `graph/example.generated.yaml:701` "source: substreamAnalyticsInput" — `subject:0bd88d0e31a0 rule:2e78dd3a737a`
- [x] SA-LIFECYCLE-003 — `analyticsService/invokeSubstreamAnalytics/substreamAnalyticsInput` — ok — `graph/example.generated.yaml:707` "type: Input" / `analyticsservice/internal/functions/endpoint/substream_analytics_input_source.hpp:38` "void stop(servicelib::Context) override {}" — `subject:eb58bfca129b rule:ee358bb03985`
- [x] SA-LIFECYCLE-003 — `analyticsService/invokeSubstreamAnalytics/writeSubstreamAnalytics` — ok — `graph/example.generated.yaml:713` "type: Sink" / `analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp:41` "void endRequest(" — `subject:0ef1a7e6b37e rule:ee358bb03985`
