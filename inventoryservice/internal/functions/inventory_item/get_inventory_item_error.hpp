#pragma once

#include <chrono>
#include <cstddef>
#include <memory>
#include <stdexcept>
#include <tuple>
#include <utility>
#include <vector>

#include <userver/engine/task/task_with_result.hpp>
#include <userver/utils/async.hpp>

#include <servicelib/runtime/base.hpp>
#include <servicelib/runtime/common.hpp>
#include <servicelib/runtime/config/stream_types.hpp>
#include <servicelib/runtime/consumer.hpp>
#include <servicelib/runtime/context.hpp>
#include <servicelib/runtime/environment/environment.hpp>

#include <example/model/types/order_item_result.hpp>
#include <inventoryservice/internal/types/inventory_failure.hpp>

namespace example::inventory_service::functions {

// When inventory processing fails, return an OUT_OF_STOCK result with the
// available quantity reported by the inventory check.
// Preserve the order and item identity, requested quantity and unit price, and
// add the message that inventory is out of stock.
//
// User-owned callable. Its operator is checked by servicelib::StreamFunction
// when the generated stream graph binds it to an operator.
struct GetInventoryItemError final {
  template <typename Output>
  void operator()(
      servicelib::MessageContext context, servicelib::IStream& stream,
      const example::inventory_service::types::InventoryFailure& value,
      Output&& out) const {
    (void)stream;
    const auto& item = value.item;
    out.out(std::move(context),
            example::model::types::OrderItemResult{
                item.order_id, item.item_id, item.sku, item.quantity,
                value.available_qty, false, "OUT_OF_STOCK", item.unit_price,
                "inventory is out of stock"});
  }
};

struct GetInventoryItemErrorDependencies {};

inline userver::engine::TaskWithResult<std::unique_ptr<GetInventoryItemError>>
MakeGetInventoryItemError(
    servicelib::Context context,
    const servicelib::config::MapStreamConfig& config,
    servicelib::IServiceEnvironment& environment,
    const GetInventoryItemErrorDependencies* dependencies) {
  (void)config;
  (void)dependencies;
  return userver::utils::Async(
      "make-get_inventory_item_error",
      [context = std::move(context), &environment]() mutable {
        (void)context;
        (void)environment;

        return std::make_unique<GetInventoryItemError>();
      });
}

}  // namespace example::inventory_service::functions
