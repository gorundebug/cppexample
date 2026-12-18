#include <gtest/gtest.h>

#include "analyticsservice/internal/functions/substreamanalytics/build_substream_analytics_result.hpp"
#include "analyticsservice/internal/functions/test_stream.hpp"

namespace example::analytics_service::functions {

TEST(BuildSubstreamAnalyticsResult, DoublesValueAndPreservesKey) {
  BuildSubstreamAnalyticsResult function;
  test::Stream stream;
  test::Collector<types::AnalyticsResult> out;
  const types::AnalyticsEvent value{"substream", 7, "input"};
  function({}, stream, value, out);
  ASSERT_EQ(out.values.size(), 1U);
  EXPECT_EQ(out.values[0].key, "substream");
  EXPECT_EQ(out.values[0].total, 14);
  EXPECT_EQ(out.values[0].kind, "substream");
  EXPECT_EQ(value.value, 7);
}

}  // namespace example::analytics_service::functions
