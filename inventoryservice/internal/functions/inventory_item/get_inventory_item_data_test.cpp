#include <atomic>
#include <barrier>
#include <exception>
#include <optional>
#include <string>
#include <thread>
#include <utility>
#include <vector>

#include <gtest/gtest.h>

#include "inventoryservice/internal/functions/inventory_item/get_inventory_item_data.hpp"
#include "inventoryservice/internal/functions/test_stream.hpp"

namespace example::inventory_service::functions {

namespace {

struct ResultCollector final {
  std::optional<example::model::types::OrderItemResult> value;

  void out(servicelib::MessageContext,
           example::model::types::OrderItemResult result) {
    value = std::move(result);
  }
};

struct ErrorCollector final {
  std::optional<example::inventory_service::types::InventoryFailure> value;

  void out(servicelib::MessageContext,
           example::inventory_service::types::InventoryFailure error) {
    value = std::move(error);
  }
};

}  // namespace

TEST(GetInventoryItemData, ReservesAvailableStockAndPreservesPrice) {
  GetInventoryItemData function;
  ResultCollector success;
  ErrorCollector failure;
  test::Stream stream;

  function(
      servicelib::MessageContext{}, stream,
      example::model::types::OrderItem{"order-1", "item-1", "SKU-001", 3, 12.5},
      success, failure);

  if (!success.value.has_value()) {
    FAIL() << "no reservation result";
  }
  EXPECT_FALSE(failure.value.has_value());
  EXPECT_EQ(success.value->available_qty, 3);
  EXPECT_TRUE(success.value->reserved);
  EXPECT_EQ(success.value->status, "CONFIRMED");
  EXPECT_DOUBLE_EQ(success.value->unit_price, 12.5);
}

TEST(GetInventoryItemData, RoutesInsufficientStockToErrorOutput) {
  GetInventoryItemData function;
  ResultCollector success;
  ErrorCollector failure;
  test::Stream stream;

  function(
      servicelib::MessageContext{}, stream,
      example::model::types::OrderItem{"order-1", "item-1", "UNKNOWN", 3, 4.25},
      success, failure);

  EXPECT_FALSE(success.value.has_value());
  if (!failure.value.has_value()) {
    FAIL() << "no inventory failure";
  }
  const auto& failure_data = *failure.value;
  EXPECT_EQ(failure_data.available_qty, 0);
  EXPECT_EQ(failure_data.item.order_id, "order-1");
  EXPECT_EQ(failure_data.item.item_id, "item-1");
  EXPECT_EQ(failure_data.item.sku, "UNKNOWN");
  EXPECT_EQ(failure_data.item.quantity, 3);
  EXPECT_DOUBLE_EQ(failure_data.item.unit_price, 4.25);
}

TEST(GetInventoryItemData, RejectedReservationDoesNotConsumeStock) {
  GetInventoryItemData function;
  test::Stream stream;
  ResultCollector success;
  ErrorCollector failure;
  function(servicelib::MessageContext{}, stream,
           example::model::types::OrderItem{"order-1", "rejected", "SKU-003",
                                            26, 5.0},
           success, failure);
  if (!failure.value.has_value()) {
    FAIL() << "no inventory failure";
  }
  EXPECT_EQ(failure.value->available_qty, 25);
  EXPECT_FALSE(success.value.has_value());
  failure.value.reset();
  function(servicelib::MessageContext{}, stream,
           example::model::types::OrderItem{"order-1", "accepted", "SKU-003",
                                            25, 5.0},
           success, failure);
  if (!success.value.has_value()) {
    FAIL() << "no reservation result";
  }
  EXPECT_TRUE(success.value->reserved);
  EXPECT_EQ(success.value->available_qty, 25);
  EXPECT_FALSE(failure.value.has_value());
}

TEST(GetInventoryItemData, ConcurrentReservationsNeverOverdrawStock) {
  GetInventoryItemData function;
  constexpr int worker_count = 16;
  std::barrier ready(worker_count);
  std::atomic<int> accepted{0};
  std::atomic<int> rejected{0};
  std::vector<std::jthread> workers;
  workers.reserve(worker_count);
  for (int i = 0; i < worker_count; ++i) {
    workers.emplace_back([&, i] {
      test::Stream stream;
      ResultCollector success;
      ErrorCollector failure;
      const example::model::types::OrderItem item{"order-1", std::to_string(i),
                                                  "SKU-001", 10, 5.0};
      ready.arrive_and_wait();
      function(servicelib::MessageContext{}, stream, item, success, failure);
      if (success.value.has_value() && success.value->reserved) {
        ++accepted;
      } else if (failure.value.has_value()) {
        EXPECT_EQ(failure.value->available_qty, 0);
        ++rejected;
      }
    });
  }
  workers.clear();
  EXPECT_EQ(accepted.load(), 10);
  EXPECT_EQ(rejected.load(), worker_count - 10);
}

TEST(GetInventoryItemData, StartsWithTheDocumentedStock) {
  const std::vector<std::pair<std::string, int>> documented{
      {"SKU-001", 100}, {"SKU-002", 50}, {"SKU-003", 25}};
  for (const auto& [sku, stock] : documented) {
    GetInventoryItemData function;
    test::Stream stream;
    ResultCollector success;
    ErrorCollector failure;
    const example::model::types::OrderItem item{"order-1", "item-1", sku,
                                                stock + 1, 1.0};
    function(servicelib::MessageContext{}, stream, item, success, failure);
    EXPECT_FALSE(success.value.has_value());
    if (!failure.value.has_value()) {
      FAIL() << sku;
    }
    EXPECT_EQ(failure.value->available_qty, stock) << sku;
  }
}

}  // namespace example::inventory_service::functions
