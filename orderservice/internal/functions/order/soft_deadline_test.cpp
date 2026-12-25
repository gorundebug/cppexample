#include <chrono>
#include <exception>
#include <stdexcept>

#include <gtest/gtest.h>

#include "orderservice/internal/functions/order/soft_deadline.hpp"
#include "orderservice/internal/functions/test_stream.hpp"

namespace example::order_service::functions {

TEST(SoftDeadline, DefaultHasZeroMarginWithoutRequestDeadline) {
  SoftDeadline function;
  test::Stream stream;
  EXPECT_EQ(function(servicelib::MessageContext{}, stream,
                     example::order_service::types::Order{}),
            std::chrono::steady_clock::duration::zero());
}

TEST(SoftDeadline, UsesConfiguredMarginWithoutRequestDeadline) {
  using namespace std::chrono_literals;
  SoftDeadline function{125ms};
  test::Stream stream;
  const auto delay = function(
      servicelib::MessageContext{},
      stream,
      example::order_service::types::Order{});
  EXPECT_EQ(delay, 125ms);
}

TEST(SoftDeadline, FiresBeforeRequestDeadline) {
  using namespace std::chrono_literals;
  SoftDeadline function{100ms};
  test::Stream stream;
  const auto context = servicelib::MessageContext{}.withDeadline(
      std::chrono::steady_clock::now() + 500ms);
  const auto delay =
      function(context, stream, example::order_service::types::Order{});
  EXPECT_GE(delay, 350ms);
  EXPECT_LE(delay, 400ms);
}

TEST(SoftDeadline, DropsTheOrderWhenTheDelayIsRejected) {
  SoftDeadline function;
  test::Stream stream;
  int output = 0;
  EXPECT_NO_THROW(function.delayError(servicelib::MessageContext{}, stream,
                      example::order_service::types::Order{},
                      std::make_exception_ptr(std::runtime_error("rejected")),
                      output));
}

}  // namespace example::order_service::functions
