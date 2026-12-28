#include "orderservice/internal/functions/endpoint/process_order_item_sink.hpp"
#include <gtest/gtest.h>
#include <vector>
#include "orderservice/internal/functions/test_log.hpp"
#include "orderservice/internal/functions/test_stream.hpp"

namespace example::order_service::functions {

namespace {
using Request = inventoryserviceapi::processorderitem::ProcessOrderItemRequest;
using Response =
    inventoryserviceapi::processorderitem::ProcessOrderItemResponse;
using Item = example::model::types::OrderItem;
using Result = example::model::types::OrderItemResult;
struct Stream {
  std::vector<Result> values;
  void collect(servicelib::MessageContext, Result value) {
    values.push_back(std::move(value));
  }
};
struct Sender {
  std::vector<Request> values;
  void send(Request value) { values.push_back(std::move(value)); }
};
}  // namespace

TEST(ProcessOrderItemSink, PreservesRequestIdentityOnSuccessAndError) {
  test::RecordingLogger logger;
  ProcessOrderItemSink function{logger};
  Stream stream;
  Sender sender;
  const Item item{"order-1", "item-1", "SKU-1", 2, 12.5};
  auto begin = function.beginRequest({}, stream);
  function.consumeMessage(begin.context, stream, begin.state, item, sender,
                          std::monostate{});
  ASSERT_EQ(sender.values.size(), 1U);
  EXPECT_EQ(sender.values[0].order_id(), "order-1");
  EXPECT_EQ(sender.values[0].item_id(), "item-1");
  EXPECT_EQ(sender.values[0].sku(), "SKU-1");
  EXPECT_EQ(sender.values[0].quantity(), 2);
  Response response;
  response.set_available_qty(3);
  response.set_reserved(true);
  response.set_status("CONFIRMED");
  function.handleResponse(begin.context, stream, begin.state, response);
  ASSERT_EQ(stream.values.size(), 1U);
  EXPECT_EQ(stream.values[0].order_id, item.order_id);
  EXPECT_EQ(stream.values[0].item_id, item.item_id);
  EXPECT_EQ(stream.values[0].unit_price, item.unit_price);
  EXPECT_EQ(stream.values[0].available_qty, 3);
  EXPECT_TRUE(stream.values[0].reserved);
  EXPECT_EQ(stream.values[0].status, "CONFIRMED");
  function.endRequest(
      begin.context, stream,
      std::make_exception_ptr(std::runtime_error("unavailable")), begin.state);
  ASSERT_EQ(stream.values.size(), 2U);
  EXPECT_EQ(stream.values[1].order_id, item.order_id);
  EXPECT_EQ(stream.values[1].item_id, item.item_id);
  EXPECT_FALSE(stream.values[1].reserved);
  EXPECT_EQ(stream.values[1].status, "PROCESSING_ERROR");
  EXPECT_EQ(stream.values[1].error, "unavailable");
  EXPECT_EQ(logger.errors, std::vector<std::string>{"unavailable"});
}

}  // namespace example::order_service::functions
