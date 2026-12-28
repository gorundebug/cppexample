#include <optional>
#include <utility>

#include <gtest/gtest.h>

#include "orderservice/internal/functions/order/map_order_item_result_to_order_state.hpp"
#include "orderservice/internal/functions/test_stream.hpp"

namespace example::order_service::functions {

namespace {
struct StateCollector final {
  std::optional<example::order_service::types::OrderState> value;
  void out(servicelib::MessageContext,
           example::order_service::types::OrderState state) {
    value = std::move(state);
  }
};
}  // namespace

TEST(MapOrderItemResultToOrderState, MapsReservationResult) {
  const auto before = NowString();
  MapOrderItemResultToOrderState function;
  StateCollector out;
  test::Stream stream;
  function(
      servicelib::MessageContext{}, stream,
      example::model::types::OrderItemResult{
          "order-1", "item-1", "SKU-001", 2, 2, true, "CONFIRMED", 7.0, {}},
      out);

  if (!out.value.has_value()) {
    FAIL() << "the function emitted nothing";
  }
  EXPECT_EQ(out.value->order_id, "order-1");
  EXPECT_EQ(out.value->status, "CONFIRMED");
  ASSERT_EQ(out.value->confirmed_items.size(), 1);
  EXPECT_EQ(out.value->confirmed_items.front().item_id, "item-1");
  EXPECT_LE(before, out.value->processed_at);
  EXPECT_LE(out.value->processed_at, NowString());
}

TEST(MapOrderItemResultToOrderState, RejectedItemMakesTheOrderPartial) {
  MapOrderItemResultToOrderState function;
  StateCollector out;
  test::Stream stream;
  function(
      servicelib::MessageContext{}, stream,
      example::model::types::OrderItemResult{
          "order-2", "item-2", "SKU-002", 4, 1, false, "OUT_OF_STOCK", 7.0, {}},
      out);

  if (!out.value.has_value()) {
    FAIL() << "the function emitted nothing";
  }
  EXPECT_EQ(out.value->order_id, "order-2");
  EXPECT_EQ(out.value->status, "PARTIALLY_CONFIRMED");
  ASSERT_EQ(out.value->confirmed_items.size(), 1);
  EXPECT_FALSE(out.value->confirmed_items.front().reserved);
}

}  // namespace example::order_service::functions
