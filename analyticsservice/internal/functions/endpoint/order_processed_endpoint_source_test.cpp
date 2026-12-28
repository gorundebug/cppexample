#include <concepts>
#include <exception>
#include <functional>
#include <memory>
#include <optional>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

#include <gtest/gtest.h>

#include "analyticsservice/internal/functions/endpoint/order_processed_endpoint_source.hpp"

namespace example::analytics_service::functions {

struct TransportErrorStream {
  std::exception_ptr error;
  void collectError(servicelib::MessageContext, std::exception_ptr value) {
    error = std::move(value);
  }
};

TEST(OrderProcessedEndpointSource, Contract) {
  static_assert(std::default_initializable<OrderProcessedEndpointSource>);
  TransportErrorStream stream;
  const auto error =
      std::make_exception_ptr(std::runtime_error("broker unavailable"));
  OrderProcessedEndpointSource{}.onError(servicelib::MessageContext{}, stream,
                                         error);
  EXPECT_EQ(stream.error, error);
}

namespace {
using OrderProcessed = example::model::types::OrderProcessed;
using servicelib::datasource::kafka::ConsumerMessage;

struct EventStream {
  std::vector<OrderProcessed> values;
  void collect(servicelib::MessageContext, OrderProcessed value) {
    values.push_back(std::move(value));
  }
};

struct CallbackState {
  std::string message_id;
  std::function<bool(const OrderProcessed&)> callback;
  bool done{};
};

struct Results {
  std::shared_ptr<CallbackState> shared;
  template <typename Callback>
  void setResultCallback(const std::string& message_id, Callback callback) {
    shared->message_id = message_id;
    shared->callback = [callback = std::move(callback)](
                           const OrderProcessed& value) mutable -> bool {
      int unused_stream = 0;
      OrderProcessedEndpointSource::State unused_state;
      return callback(servicelib::MessageContext{}, unused_stream, unused_state,
                      value);
    };
  }
  void done() { shared->done = true; }
};

constexpr auto kEvent = R"({"order_id":"order-1","event_id":"event-1",
  "status":"PARTIALLY_CONFIRMED","processed_at":"2026-08-24T00:00:00Z",
  "total_items":2,"confirmed_items":1,"failure_reason":"PARTIALLY_CONFIRMED"})";
}  // namespace

TEST(OrderProcessedEndpointSource, MarksTheMessageOnlyAfterTheResult) {
  bool marked = false;
  const ConsumerMessage message{"order-1", kEvent, "orders",
                                0,         1,      [&] { marked = true; }};
  OrderProcessedEndpointSource handler;
  EventStream stream;
  OrderProcessedEndpointSource::State state;
  auto result = std::make_shared<CallbackState>();
  handler.consumeMessage({}, stream, state, message, Results{result});
  ASSERT_EQ(stream.values.size(), 1U);
  const auto& value = stream.values[0];
  EXPECT_EQ(value.order_id, "order-1");
  EXPECT_EQ(value.status, "PARTIALLY_CONFIRMED");
  EXPECT_EQ(value.processed_at, "2026-08-24T00:00:00Z");
  EXPECT_EQ(value.total_items, 2U);
  EXPECT_EQ(value.confirmed_items, 1U);
  EXPECT_EQ(value.failure_reason, "PARTIALLY_CONFIRMED");
  EXPECT_EQ(result->message_id, "event-1");
  EXPECT_EQ(handler.getMessageId({}, stream, state, value), "event-1");
  EXPECT_FALSE(marked);
  EXPECT_TRUE(result->callback(value));
  EXPECT_TRUE(marked);
  EXPECT_TRUE(result->done);
  result->callback = {};
}

TEST(OrderProcessedEndpointSource, RejectsMalformedEvents) {
  OrderProcessedEndpointSource handler;
  EventStream stream;
  OrderProcessedEndpointSource::State state;
  for (const auto* body :
       {"", "not json", "{}",
        R"({"order_id":"order-1","event_id":"","status":"CONFIRMED",
            "processed_at":"2026-08-24T00:00:00Z","total_items":1,
            "confirmed_items":1,"failure_reason":""})"}) {
    const ConsumerMessage message{"order-1", body, "orders", 0, 1};
    EXPECT_THROW(
        handler.consumeMessage({}, stream, state, message,
                               Results{std::make_shared<CallbackState>()}),
        std::exception)
        << body;
  }
  EXPECT_TRUE(stream.values.empty());
}

}  // namespace example::analytics_service::functions
