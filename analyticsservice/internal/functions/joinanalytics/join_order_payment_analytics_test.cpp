#include <gtest/gtest.h>

#include "analyticsservice/internal/functions/joinanalytics/join_order_payment_analytics.hpp"
#include "analyticsservice/internal/functions/test_stream.hpp"

namespace example::analytics_service::functions {

TEST(JoinOrderPaymentAnalytics, WaitsForBothSides) {
  JoinOrderPaymentAnalytics function;
  test::Stream stream;
  test::Collector<types::AnalyticsResult> out;
  std::string key = "order-1";
  std::pair<std::vector<types::AnalyticsEvent>,
            std::vector<types::AnalyticsEvent>>
      values;
  values.first.push_back({key, 10, "order"});
  EXPECT_FALSE(function({}, stream, key, values, out, std::exception_ptr{}));
  EXPECT_TRUE(out.values.empty());
  values.second.push_back({key, 20, "payment"});
  EXPECT_TRUE(function({}, stream, key, values, out, std::exception_ptr{}));
  ASSERT_EQ(out.values.size(), 1U);
  EXPECT_EQ(out.values[0].key, key);
  EXPECT_EQ(out.values[0].total, 30);
  EXPECT_EQ(out.values[0].kind, "join");
}

}  // namespace example::analytics_service::functions
