#include <gtest/gtest.h>

#include "analyticsservice/internal/functions/endpoint/substream_analytics_result_sink.hpp"
#include "analyticsservice/internal/functions/test_stream.hpp"

namespace example::analytics_service::functions {

TEST(SubstreamAnalyticsResultSink, AcceptsExpectedResultAndRejectsIncorrectValue) {
  SubstreamAnalyticsResultSink function;
  test::Stream stream;
  const types::AnalyticsResult good{"substream", 14, "substream"};
  const types::AnalyticsResult bad{"substream", 13, "substream"};
  auto begin = function.beginRequest({}, stream);
  EXPECT_TRUE(function.getStreamId({}, good).empty());
  EXPECT_NO_THROW(function.consumeMessage(begin.context, stream, begin.state, good));
  EXPECT_THROW(function.consumeMessage(begin.context, stream, begin.state, bad), std::runtime_error);
  function.endRequest(begin.context, stream, {}, begin.state);
}

}  // namespace example::analytics_service::functions
