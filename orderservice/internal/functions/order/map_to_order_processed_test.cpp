#include <optional>
#include <utility>
#include <vector>

#include <gtest/gtest.h>

#include "orderservice/internal/functions/order/map_to_order_processed.hpp"
#include "orderservice/internal/functions/test_stream.hpp"

namespace example::order_service::functions {

namespace {
struct EventCollector final {
  std::optional<example::model::types::OrderProcessed> value;
  void out(servicelib::MessageContext,
           example::model::types::OrderProcessed event) {
    value = std::move(event);
  }
};
}  // namespace

TEST(MapToOrderProcessed, ProducesEvent) {
  MapToOrderProcessed function;
  EventCollector out;
  test::Stream stream;
  function(
      servicelib::MessageContext{}, stream,
      example::order_service::types::OrderState{
          "order-1",
          "PARTIALLY_CONFIRMED",
          {
              {"order-1", "item-1", "SKU-1", 1, 1, true, "CONFIRMED", 10.0, {}},
              {"order-1",
               "item-2",
               "SKU-2",
               1,
               0,
               false,
               "OUT_OF_STOCK",
               20.0,
               {}},
          },
          30.0,
          "2026-08-16T12:30:00Z",
      },
      out);

  if (!out.value.has_value()) {
    FAIL() << "the function emitted nothing";
  }
  EXPECT_EQ(out.value->order_id, "order-1");
  EXPECT_EQ(out.value->event_id, "7:order-15:items6:item-16:item-2");
  EXPECT_EQ(out.value->status, "PARTIALLY_CONFIRMED");
  EXPECT_EQ(out.value->processed_at, "2026-08-16T12:30:00Z");
  EXPECT_EQ(out.value->total_items, 2U);
  EXPECT_EQ(out.value->confirmed_items, 1U);
  EXPECT_EQ(out.value->failure_reason, "PARTIALLY_CONFIRMED");
}

TEST(MapToOrderProcessed, EventIdIsStableAndDependsOnTheResult) {
  using Items = std::vector<example::model::types::OrderItemResult>;
  const auto event = [](const char* status, Items items) {
    MapToOrderProcessed function;
    EventCollector out;
    test::Stream stream;
    const example::order_service::types::OrderState state{
        "order-1", status, std::move(items), 0, "2026-08-16T12:30:00Z"};
    function(servicelib::MessageContext{}, stream, state, out);
    return out.value.value_or(example::model::types::OrderProcessed{});
  };
  const example::model::types::OrderItemResult one{
      "order-1", "item-1", "SKU-1", 1, 1, true, "CONFIRMED", 1.0, {}};
  const example::model::types::OrderItemResult two{
      "order-1", "item-2", "SKU-2", 1, 1, true, "CONFIRMED", 1.0, {}};
  const auto confirmed = event("CONFIRMED", {two, one});
  EXPECT_EQ(confirmed.event_id, "7:order-15:items6:item-16:item-2");
  EXPECT_EQ(event("CONFIRMED", {one, two}).event_id, confirmed.event_id);
  EXPECT_EQ(confirmed.confirmed_items, 2U);
  EXPECT_EQ(confirmed.failure_reason, "");
  const auto timeout = event("TIMED_OUT", {});
  EXPECT_EQ(timeout.event_id, "7:order-17:timeout");
  EXPECT_EQ(timeout.total_items, 0U);
  EXPECT_EQ(timeout.failure_reason, "TIMED_OUT");
}

}  // namespace example::order_service::functions
