#include "inventoryservice/internal/functions/endpoint/process_order_item_source.hpp"
#include <gtest/gtest.h>
#include <functional>
#include <vector>
#include "inventoryservice/internal/functions/test_stream.hpp"

namespace example::inventory_service::functions {

namespace {
using Request = inventoryserviceapi::processorderitem::ProcessOrderItemRequest;
using Response =
    inventoryserviceapi::processorderitem::ProcessOrderItemResponse;
using Item = example::model::types::OrderItem;
using Result = example::model::types::OrderItemResult;
struct Stream {
  std::vector<Item> values;
  void collect(servicelib::MessageContext, Item value) {
    values.push_back(std::move(value));
  }
};
struct Sender {
  std::vector<Response> values;
  void send(Response value) { values.push_back(std::move(value)); }
};
using Callback =
    std::function<bool(servicelib::MessageContext, Stream&,
                       ProcessOrderItemSource::State&, const Result&, Sender&)>;
struct ResultContext {
  std::string* key;
  Callback* callback;
  void setResultCallback(std::string id, Callback function) {
    *key = std::move(id);
    *callback = std::move(function);
  }
};
}  // namespace

TEST(ProcessOrderItemSource, MapsRequestAndCorrelatesResponse) {
  ProcessOrderItemSource function;
  Stream stream;
  Sender sender;
  Request request;
  request.set_order_id("order-1");
  request.set_item_id("item-1");
  request.set_sku("SKU-1");
  request.set_quantity(2);
  std::string key;
  Callback callback;
  auto begin = function.beginRequest({}, stream);
  function.consumeMessage(begin.context, stream, begin.state, request,
                          ResultContext{&key, &callback}, sender);
  ASSERT_EQ(stream.values.size(), 1U);
  EXPECT_EQ(stream.values[0].order_id, "order-1");
  EXPECT_EQ(stream.values[0].item_id, "item-1");
  EXPECT_EQ(stream.values[0].sku, "SKU-1");
  EXPECT_EQ(stream.values[0].quantity, 2);
  EXPECT_EQ(key, "item-1");
  EXPECT_TRUE(sender.values.empty());
  ASSERT_TRUE(callback);
  const Result result{"order-1", "item-1",    "SKU-1", 2, 3,
                      true,      "CONFIRMED", 0.0,     ""};
  EXPECT_EQ(function.getMessageId(begin.context, stream, begin.state, result),
            key);
  EXPECT_TRUE(callback(begin.context, stream, begin.state, result, sender));
  ASSERT_EQ(sender.values.size(), 1U);
  EXPECT_EQ(sender.values[0].available_qty(), 3);
  EXPECT_TRUE(sender.values[0].reserved());
  EXPECT_EQ(sender.values[0].status(), "CONFIRMED");
  function.eof(begin.context, stream, begin.state);
  function.endRequest(begin.context, stream, {}, begin.state);
}

TEST(ProcessOrderItemSource,
     ReturnsOutOfStockAndEndsFailedTransportWithoutReply) {
  ProcessOrderItemSource function;
  Stream stream;
  Sender sender;
  Request request;
  request.set_order_id("order-2");
  request.set_item_id("item-2");
  request.set_sku("SKU-001");
  request.set_quantity(10);
  std::string key;
  Callback callback;
  auto begin = function.beginRequest({}, stream);
  function.consumeMessage(begin.context, stream, begin.state, request,
                          ResultContext{&key, &callback}, sender);
  ASSERT_EQ(stream.values.size(), 1U);
  EXPECT_EQ(key, "item-2");
  EXPECT_TRUE(sender.values.empty());
  ASSERT_TRUE(callback);
  const Result result{"order-2", "item-2",       "SKU-001", 10, 2,
                      false,     "OUT_OF_STOCK", 0.0,       ""};
  EXPECT_TRUE(callback(begin.context, stream, begin.state, result, sender));
  ASSERT_EQ(sender.values.size(), 1U);
  EXPECT_FALSE(sender.values[0].reserved());
  EXPECT_EQ(sender.values[0].available_qty(), 2);
  EXPECT_EQ(sender.values[0].status(), "OUT_OF_STOCK");
  function.eof(begin.context, stream, begin.state);
  function.endRequest(begin.context, stream, {}, begin.state);
  auto failed = function.beginRequest({}, stream);
  const auto error =
      std::make_exception_ptr(std::runtime_error("transport cancelled"));
  EXPECT_THROW(function.endRequest(failed.context, stream, error, failed.state),
               std::runtime_error);
  EXPECT_EQ(sender.values.size(), 1U);
}

}  // namespace example::inventory_service::functions
