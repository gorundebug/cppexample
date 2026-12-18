#include <gtest/gtest.h>

#include "analyticsservice/internal/functions/endpoint/high_value_analytics_sink.hpp"
#include "analyticsservice/internal/functions/test_stream.hpp"

namespace example::analytics_service::functions {

TEST(HighValueAnalyticsSink, AcceptsExpectedResultAndRejectsIncorrectValue) {
  HighValueAnalyticsSink function;
  test::Stream stream;
  const types::AnalyticsResult good{"high-value", 60, "multi"};
  const types::AnalyticsResult bad{"high-value", 59, "multi"};
  auto begin = function.beginRequest({}, stream);
  EXPECT_TRUE(function.getStreamId({}, good).empty());
  EXPECT_NO_THROW(function.consumeMessage(begin.context, stream, begin.state, good));
  EXPECT_THROW(function.consumeMessage(begin.context, stream, begin.state, bad), std::runtime_error);
  function.endRequest(begin.context, stream, {}, begin.state);
}

}  // namespace example::analytics_service::functions
