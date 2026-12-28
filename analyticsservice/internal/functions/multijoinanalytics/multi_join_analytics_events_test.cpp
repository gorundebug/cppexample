#include <gtest/gtest.h>

#include "analyticsservice/internal/functions/multijoinanalytics/multi_join_analytics_events.hpp"
#include "analyticsservice/internal/functions/test_log.hpp"
#include "analyticsservice/internal/functions/test_stream.hpp"

namespace example::analytics_service::functions {

TEST(MultiJoinAnalyticsEvents, WaitsForAllThreeSides) {
  using Event = types::AnalyticsEvent;
  test::RecordingLogger logger;
  MultiJoinAnalyticsEvents function{logger};
  test::Stream stream;
  test::Collector<types::AnalyticsResult> out;
  std::string key = "order-1";
  std::tuple<std::vector<Event>, std::vector<Event>, std::vector<Event>> values;
  std::get<0>(values).push_back({key, 10, "order"});
  EXPECT_FALSE(function({}, stream, key, values, out, std::exception_ptr{}));
  std::get<1>(values).push_back({key, 20, "payment"});
  EXPECT_FALSE(function({}, stream, key, values, out, std::exception_ptr{}));
  EXPECT_TRUE(out.values.empty());
  std::get<2>(values).push_back({key, 30, "shipment"});
  EXPECT_TRUE(function({}, stream, key, values, out, std::exception_ptr{}));
  ASSERT_EQ(out.values.size(), 1U);
  EXPECT_EQ(out.values[0].key, key);
  EXPECT_EQ(out.values[0].total, 60);
  EXPECT_EQ(out.values[0].kind, "multi");
}

TEST(MultiJoinAnalyticsEvents, LogsStorageFailureAndEmitsNothing) {
  using Event = types::AnalyticsEvent;
  test::RecordingLogger logger;
  MultiJoinAnalyticsEvents function{logger};
  test::Stream stream;
  test::Collector<types::AnalyticsResult> out;
  std::string key = "order-1";
  std::tuple<std::vector<Event>, std::vector<Event>, std::vector<Event>> values;
  const auto failure = std::make_exception_ptr(
      std::runtime_error("join storage is unavailable"));
  EXPECT_FALSE(function({}, stream, key, values, out, failure));
  EXPECT_TRUE(out.values.empty());
  EXPECT_EQ(logger.errors,
            std::vector<std::string>{"join storage is unavailable"});
}

}  // namespace example::analytics_service::functions
