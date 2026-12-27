#include <gtest/gtest.h>

#include "analyticsservice/internal/functions/cycleanalytics/complete_cycle_analytics.hpp"
#include "analyticsservice/internal/functions/test_stream.hpp"

namespace example::analytics_service::functions {

TEST(CompleteCycleAnalytics, RespectsCycleLimit) {
  CompleteCycleAnalytics function;
  test::Stream stream;
  EXPECT_FALSE(
      function({}, stream, types::AnalyticsEvent{"cycle", 2, "cycle"}));
  EXPECT_TRUE(function({}, stream, types::AnalyticsEvent{"cycle", 3, "cycle"}));
}

}  // namespace example::analytics_service::functions
