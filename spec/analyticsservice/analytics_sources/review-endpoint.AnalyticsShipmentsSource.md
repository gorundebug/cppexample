# Review: AnalyticsShipmentsSource

| Field | Value |
|-------|-------|
| Task | `task-endpoint.AnalyticsShipmentsSource.md` |
| Subject | `analyticsservice/internal/functions/endpoint/analytics_shipments_source.hpp` |
| Identity | `analyticsservice/cppUserver/endpoint/AnalyticsShipmentsSource/source` |

- [x] SA-MAKER-003 — ok — `analyticsservice/internal/functions/endpoint/analytics_shipments_source.hpp:68` "struct AnalyticsShipmentsSourceDependencies {};" / `analyticsservice/internal/functions/endpoint/analytics_shipments_source.hpp:85` "return std::make_unique<AnalyticsShipmentsSource>();" / `analyticsservice/internal/functions/endpoint/analytics_shipments_source.hpp:72` "MakeAnalyticsShipmentsSource(" — `subject:6e70a1bfb701 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `analyticsservice/internal/functions/endpoint/analytics_shipments_source.hpp:72` "MakeAnalyticsShipmentsSource(" / `analyticsservice/internal/app/makers.generated.cpp:118` "MakeAnalyticsShipmentsSource(" — `subject:6e70a1bfb701 rule:dbc8eaff63e2`
- [x] SA-TASK-006 — ok — `analyticsservice/internal/functions/endpoint/analytics_shipments_source.hpp:36` "Event{\"high-value\", 30, \"shipment\"}" / `analyticsservice/internal/functions/endpoint/analytics_shipments_source.hpp:39` "Event{\"standard\", 3, \"shipment\"}" — "Nothing described is missing: both events have the described keys and values." — `subject:190e7fb8aae2 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `analyticsservice/internal/functions/endpoint/analytics_shipments_source_test.cpp:39` "EXPECT_EQ(actual[i].value, expected[i].value);" — "analytics_shipments_source_test.cpp: unchanged and current; checks the exact events produced and completion only after the downstream received the value." — `subject:1a34265fe318 rule:0216d2d38799`
