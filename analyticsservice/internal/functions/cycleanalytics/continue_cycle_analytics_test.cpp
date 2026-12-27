#include <gtest/gtest.h>

#include "analyticsservice/internal/functions/cycleanalytics/continue_cycle_analytics.hpp"
#include "analyticsservice/internal/functions/test_stream.hpp"

namespace example::analytics_service::functions {

TEST(ContinueCycleAnalytics, RespectsCycleLimit) {
  ContinueCycleAnalytics function;
  test::Stream stream;
  EXPECT_TRUE(function({}, stream, types::AnalyticsEvent{"cycle", 2, "cycle"}));
  EXPECT_FALSE(
      function({}, stream, types::AnalyticsEvent{"cycle", 3, "cycle"}));
}

}  // namespace example::analytics_service::functions
