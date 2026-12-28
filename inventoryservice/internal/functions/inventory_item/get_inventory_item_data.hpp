#pragma once

#include <atomic>
#include <chrono>
#include <cstddef>
#include <memory>
#include <tuple>
#include <unordered_map>
#include <utility>
#include <vector>

#include <userver/engine/task/task_with_result.hpp>
#include <userver/utils/async.hpp>

#include <servicelib/runtime/base.hpp>
#include <servicelib/runtime/config/stream_types.hpp>
#include <servicelib/runtime/context.hpp>
#include <servicelib/runtime/environment/environment.hpp>

#include <example/model/types/order_item.hpp>
#include <example/model/types/order_item_result.hpp>
#include <inventoryservice/internal/types/inventory_failure.hpp>

namespace example::inventory_service::functions {

// Reserve the requested quantity without allowing concurrent orders to
// overdraw stock.
// On success, return CONFIRMED with the requested quantity available.
// Otherwise return OUT_OF_STOCK with the current available quantity.
// Preserve the order and item identity, requested quantity, and unit price.
// The example starts with SKU-001: 100, SKU-002: 50, and SKU-003: 25.
//
// User-owned callable. Its operator is checked by servicelib::StreamFunction
// when the generated stream graph binds it to an operator.
struct GetInventoryItemData final {
  GetInventoryItemData() : state_(std::make_shared<State>()) {
    state_->stock = {
        {"SKU-001", std::make_shared<std::atomic<std::int32_t>>(100)},
        {"SKU-002", std::make_shared<std::atomic<std::int32_t>>(50)},
        {"SKU-003", std::make_shared<std::atomic<std::int32_t>>(25)},
    };
  }

  template <typename Output, typename ErrorOutput>
  void operator()(servicelib::MessageContext context,
                  servicelib::IStream& stream,
                  const example::model::types::OrderItem& value, Output&& out,
                  ErrorOutput&& errors) const {
    (void)stream;
    std::int32_t available = 0;
    bool reserved = false;
    const auto it = state_->stock.find(value.sku);
    if (it != state_->stock.end()) {
      available = it->second->load(std::memory_order_relaxed);
      while (available >= value.quantity) {
        if (it->second->compare_exchange_weak(
                available, available - value.quantity,
                std::memory_order_relaxed, std::memory_order_relaxed)) {
          reserved = true;
          break;
        }
      }
    }

    example::model::types::OrderItemResult result{
        value.order_id,
        value.item_id,
        value.sku,
        value.quantity,
        reserved ? value.quantity : available,
        reserved,
        reserved ? "CONFIRMED" : "OUT_OF_STOCK",
        value.unit_price,
        {},
    };
    if (reserved) {
      out.out(std::move(context), std::move(result));
    } else {
      errors.out(std::move(context),
                 example::inventory_service::types::InventoryFailure{
                     value, available});
    }
  }

 private:
  struct State final {
    std::unordered_map<std::string, std::shared_ptr<std::atomic<std::int32_t>>>
        stock;
  };

  std::shared_ptr<State> state_;
};

struct GetInventoryItemDataDependencies {};

inline userver::engine::TaskWithResult<std::unique_ptr<GetInventoryItemData>>
MakeGetInventoryItemData(servicelib::Context context,
                         const servicelib::config::ProcessStreamConfig& config,
                         servicelib::IServiceEnvironment& environment,
                         const GetInventoryItemDataDependencies* dependencies) {
  (void)config;
  (void)dependencies;
  return userver::utils::Async(
      "maker-MakeGetInventoryItemData",
      [context = std::move(context), &environment]() mutable {
        (void)context;
        (void)environment;
        return std::make_unique<GetInventoryItemData>();
      });
}

}  // namespace example::inventory_service::functions
