#include <gtest/gtest.h>

#include "analyticsservice/internal/functions/endpoint/joined_analytics_sink.hpp"
#include "analyticsservice/internal/functions/test_stream.hpp"

namespace example::analytics_service::functions {

TEST(JoinedAnalyticsSink, AcceptsExpectedResultAndRejectsIncorrectValue) {
  JoinedAnalyticsSink function;
  test::Stream stream;
  const types::AnalyticsResult good{"high-value", 30, "join"};
  const types::AnalyticsResult standard{"standard", 3, "join"};
  const types::AnalyticsResult bad{"high-value", 31, "join"};
  auto begin = function.beginRequest({}, stream);
  EXPECT_TRUE(function.getStreamId({}, good).empty());
  EXPECT_NO_THROW(function.consumeMessage(begin.context, stream, begin.state, good));
  EXPECT_NO_THROW(function.consumeMessage(begin.context, stream, begin.state, standard));
  EXPECT_THROW(function.consumeMessage(begin.context, stream, begin.state, bad), std::runtime_error);
  function.endRequest(begin.context, stream, {}, begin.state);
}

}  // namespace example::analytics_service::functions
