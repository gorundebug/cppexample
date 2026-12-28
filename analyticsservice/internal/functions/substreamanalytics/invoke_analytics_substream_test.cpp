#include <memory>
#include <stdexcept>

#include <gtest/gtest.h>

#include "analyticsservice/internal/functions/substreamanalytics/invoke_analytics_substream.hpp"
#include "analyticsservice/internal/functions/test_stream.hpp"

namespace example::analytics_service::functions {

namespace {
class FakeSubstream final
    : public servicelib::ISubStream<types::AnalyticsEvent,
                                    types::AnalyticsResult> {
 public:
  void consume(
      servicelib::MessageContext context,
      servicelib::Payload<types::AnalyticsEvent> value,
      std::shared_ptr<servicelib::SubStreamCollector<types::AnalyticsResult>>
          out) override {
    EXPECT_EQ(value.get().key, "substream");
    EXPECT_EQ(value.get().value, 7);
    types::AnalyticsResult result{"substream", 14, "substream"};
    const bool complete = out->out(std::move(context), result);
    EXPECT_TRUE(complete);
  }
};
}  // namespace

TEST(InvokeAnalyticsSubstream, ForwardsResultAndSignalsCompletion) {
  InvokeAnalyticsSubstream function(std::make_shared<FakeSubstream>());
  test::Stream stream;
  test::Collector<types::AnalyticsResult> out;
  const types::AnalyticsEvent value{"substream", 7, "input"};
  function({}, stream, value, out);
  ASSERT_EQ(out.values.size(), 1U);
  EXPECT_EQ(out.values[0].key, "substream");
  EXPECT_EQ(out.values[0].total, 14);
  EXPECT_EQ(out.values[0].kind, "substream");
}

namespace {
class FailingSubstream final
    : public servicelib::ISubStream<types::AnalyticsEvent,
                                    types::AnalyticsResult> {
 public:
  void consume(
      servicelib::MessageContext, servicelib::Payload<types::AnalyticsEvent>,
      std::shared_ptr<servicelib::SubStreamCollector<types::AnalyticsResult>>)
      override {
    throw std::runtime_error("substream unavailable");
  }
};
}  // namespace

TEST(InvokeAnalyticsSubstream, FailureReachesTheCaller) {
  InvokeAnalyticsSubstream function(std::make_shared<FailingSubstream>());
  test::Stream stream;
  test::Collector<types::AnalyticsResult> out;
  const types::AnalyticsEvent value{"substream", 7, "input"};
  EXPECT_THROW(function({}, stream, value, out), std::runtime_error);
  EXPECT_TRUE(out.values.empty());
}

}  // namespace example::analytics_service::functions
