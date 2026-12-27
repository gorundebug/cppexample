#include <gtest/gtest.h>

#include "analyticsservice/internal/functions/multijoinanalytics/key_shipments_for_multi_join.hpp"
#include "analyticsservice/internal/functions/test_stream.hpp"

namespace example::analytics_service::functions {

TEST(KeyShipmentsForMultiJoin, UsesCorrelationKeyAndPreservesValue) {
  KeyShipmentsForMultiJoin function;
  test::Stream stream;
  test::Collector<
      servicelib::StreamKeyValue<std::string, types::AnalyticsEvent>>
      out;
  const types::AnalyticsEvent value{"order-1", 12, "event"};
  function({}, stream, value, out);
  ASSERT_EQ(out.values.size(), 1U);
  EXPECT_EQ(out.values[0].first, value.key);
  EXPECT_EQ(out.values[0].second.key, value.key);
  EXPECT_EQ(out.values[0].second.value, value.value);
  EXPECT_EQ(out.values[0].second.kind, value.kind);
}

}  // namespace example::analytics_service::functions
