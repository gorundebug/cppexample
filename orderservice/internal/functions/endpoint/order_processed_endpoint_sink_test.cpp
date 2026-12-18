#include <gtest/gtest.h>
#include <userver/utest/utest.hpp>
#include <userver/engine/single_consumer_event.hpp>
#include <userver/formats/json/serialize.hpp>
#include "orderservice/internal/functions/endpoint/order_processed_endpoint_sink.hpp"
#include "orderservice/internal/functions/test_stream.hpp"

namespace example::order_service::functions {

UTEST(OrderProcessedEndpointSink, SerializesJsonAndPublishesWithOrderKey) {
  OrderProcessedEndpointSink function;
  test::Stream stream;
  using namespace servicelib::datasink::kafka;
  std::string deliveredKey;
  std::string deliveredValue;
  userver::engine::SingleConsumerEvent delivered;
  userver::concurrent::BackgroundTaskStorage tasks;
  SinkMessage<std::monostate> message("orders", {},
      [&](servicelib::MessageContext, std::monostate) { delivered.Send(); },
      [] { return std::optional<std::uint32_t>{}; },
      [&](std::string key, std::string value, std::optional<std::uint32_t>) {
        deliveredKey = std::move(key);
        deliveredValue = std::move(value);
        return DeliveryResult{};
      }, tasks);
  const example::model::types::OrderProcessed order{"order-1", "CONFIRMED", "2026-08-24T00:00:00Z", 2, 2, ""};
  EXPECT_EQ(function.getStreamId({}, order), "order-1");
  auto begin = function.beginRequest({}, stream);
  function.consumeMessage(begin.context, stream, begin.state, order, message);
  ASSERT_TRUE(delivered.WaitForEventFor(userver::utest::kMaxTestWaitTime));
  tasks.CancelAndWait();
  EXPECT_EQ(deliveredKey, order.order_id);
  const auto json = userver::formats::json::FromString(deliveredValue);
  EXPECT_EQ(json["order_id"].As<std::string>(), order.order_id);
  EXPECT_EQ(json["status"].As<std::string>(), order.status);
  EXPECT_EQ(json["confirmed_items"].As<int>(), 2);
  function.endRequest(begin.context, stream, {}, begin.state);
}

}  // namespace example::order_service::functions
