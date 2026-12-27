#include <gtest/gtest.h>

#include "analyticsservice/internal/functions/multijoinanalytics/route_analytics_result.hpp"
#include "analyticsservice/internal/functions/test_stream.hpp"

namespace example::analytics_service::functions {

TEST(RouteAnalyticsResult, SelectsBranchAtThreshold) {
  RouteAnalyticsResult function;
  test::Stream stream;
  EXPECT_EQ(
      function({}, stream, types::AnalyticsResult{"high-value", 50, "multi"}),
      0U);
  EXPECT_EQ(
      function({}, stream, types::AnalyticsResult{"standard", 49, "multi"}),
      1U);
}

}  // namespace example::analytics_service::functions
