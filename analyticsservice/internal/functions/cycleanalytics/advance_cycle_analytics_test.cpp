#include <gtest/gtest.h>

#include "analyticsservice/internal/functions/cycleanalytics/advance_cycle_analytics.hpp"
#include "analyticsservice/internal/functions/test_stream.hpp"

namespace example::analytics_service::functions {

TEST(AdvanceCycleAnalytics, IncrementsWithoutMutatingInput) {
  AdvanceCycleAnalytics function;
  test::Stream stream;
  test::Collector<types::AnalyticsEvent> out;
  const types::AnalyticsEvent value{"cycle", 1, "cycle"};
  function({}, stream, value, out);
  ASSERT_EQ(out.values.size(), 1U);
  EXPECT_EQ(out.values[0].key, "cycle");
  EXPECT_EQ(out.values[0].value, 2);
  EXPECT_EQ(out.values[0].kind, "cycle");
  EXPECT_EQ(value.value, 1);
}

}  // namespace example::analytics_service::functions
