#include <gtest/gtest.h>

#include "analyticsservice/internal/functions/analytics/count_order_processed.hpp"
#include "analyticsservice/internal/functions/test_stream.hpp"

namespace example::analytics_service::functions {

namespace {
class Counter final : public servicelib::metrics::Int64Counter {
 public:
  explicit Counter(std::int64_t& value) : value_(value) {}
  void inc() override { ++value_; }
  void add(std::int64_t value) override { value_ += value; }

 private:
  std::int64_t& value_;
};
}  // namespace

TEST(CountOrderProcessed, CountsAndForwardsBothOutcomesUnchanged) {
  using Order = example::model::types::OrderProcessed;
  std::int64_t successfulCount = 0;
  std::int64_t unsuccessfulCount = 0;
  CountOrderProcessed function(std::make_unique<Counter>(successfulCount),
                               std::make_unique<Counter>(unsuccessfulCount));
  test::Stream stream;
  test::Collector<Order> out;
  test::Collector<std::exception_ptr> errors;
  const Order successful{"order-1", "CONFIRMED", "2026-08-24T00:00:00Z", 1,
                         1,         "",          "order-1-item-a"};
  const Order unsuccessful{"order-1", "FAILED", "2026-08-24T00:00:00Z", 1,
                           0,         "FAILED", "order-1-item-b"};
  function({}, stream, successful, out, errors);
  function({}, stream, unsuccessful, out, errors);
  function({}, stream, successful, out, errors);
  ASSERT_EQ(out.values.size(), 3U);
  EXPECT_EQ(out.values[0].order_id, successful.order_id);
  EXPECT_EQ(out.values[0].status, successful.status);
  EXPECT_EQ(out.values[1].order_id, unsuccessful.order_id);
  EXPECT_EQ(out.values[1].status, unsuccessful.status);
  EXPECT_TRUE(errors.values.empty());
  EXPECT_EQ(successfulCount, 1);
  EXPECT_EQ(unsuccessfulCount, 1);
}

}  // namespace example::analytics_service::functions
