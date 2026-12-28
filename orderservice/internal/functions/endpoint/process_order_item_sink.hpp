#pragma once

#include <exception>
#include <memory>
#include <stdexcept>
#include <string>
#include <utility>
#include <variant>

#include <proto/inventoryserviceapi/processorderitem/processorderitem.pb.h>
#include <userver/engine/task/task_with_result.hpp>
#include <userver/utils/async.hpp>

#include <servicelib/runtime/common.hpp>
#include <servicelib/runtime/config/endpoint_types.hpp>
#include <servicelib/runtime/environment/environment.hpp>

#include <example/model/types/order_item.hpp>
#include <example/model/types/order_item_result.hpp>
#include <orderservice/internal/functions/log_error.hpp>

namespace example::order_service::functions {

// Reserve inventory for one order item using its order ID, item ID, SKU, and
// quantity.
// Return the available quantity, reservation outcome, and status. The caller
// combines this response with the original identity, requested quantity, and
// unit price.
// If the inventory call fails, the caller returns a non-reserved
// PROCESSING_ERROR result with the failure message.
//
// User-owned transport mapping. The generated endpoint owns request
// correlation, cancellation, metrics and graceful shutdown.
struct ProcessOrderItemSink final {
  explicit ProcessOrderItemSink(servicelib::log::Logger& logger)
      : logger_(&logger) {}

  struct State final {
    std::string order_id;
    std::string item_id;
    std::string sku;
    std::int32_t requested_qty{0};
    double unit_price{0.0};
  };

  servicelib::BeginResult<State> beginRequest(
      servicelib::MessageContext context, auto&) const {
    return {std::move(context), State{}};
  }

  void consumeMessage(servicelib::MessageContext context, auto& stream_context,
                      State& state,
                      const example::model::types::OrderItem& value,
                      auto& sender, auto result_context) const {
    (void)context;
    (void)stream_context;
    (void)result_context;
    state.order_id = value.order_id;
    state.item_id = value.item_id;
    state.sku = value.sku;
    state.requested_qty = value.quantity;
    state.unit_price = value.unit_price;

    inventoryserviceapi::processorderitem::ProcessOrderItemRequest request;
    request.set_order_id(value.order_id);
    request.set_item_id(value.item_id);
    request.set_sku(value.sku);
    request.set_quantity(value.quantity);
    sender.send(std::move(request));
  }

  void handleResponse(
      servicelib::MessageContext context, auto& stream_context, State& state,
      const inventoryserviceapi::processorderitem::ProcessOrderItemResponse&
          response) const {
    stream_context.collect(std::move(context),
                           example::model::types::OrderItemResult{
                               state.order_id,
                               state.item_id,
                               state.sku,
                               state.requested_qty,
                               response.available_qty(),
                               response.reserved(),
                               response.status(),
                               state.unit_price,
                               {},
                           });
  }

  void endRequest(servicelib::MessageContext context, auto& stream_context,
                  std::exception_ptr error, State& state) const noexcept {
    if (!error) return;
    try {
      LogError(*logger_, "order item request failed", error);
      stream_context.collect(std::move(context),
                             example::model::types::OrderItemResult{
                                 state.order_id,
                                 state.item_id,
                                 state.sku,
                                 state.requested_qty,
                                 0,
                                 false,
                                 "PROCESSING_ERROR",
                                 state.unit_price,
                                 ErrorText(error),
                             });
    } catch (...) {
      // endRequest is noexcept by contract; downstream shutdown must continue.
      LogError(*logger_, "order item failure was not delivered",
               std::current_exception());
    }
  }

 private:
  // Owned by the environment, which outlives the function.
  servicelib::log::Logger* logger_;
};

struct ProcessOrderItemSinkDependencies {};

inline userver::engine::TaskWithResult<std::unique_ptr<ProcessOrderItemSink>>
MakeProcessOrderItemSink(servicelib::Context context,
                         const servicelib::config::GrpcEndpointConfig& config,
                         servicelib::IServiceEnvironment& environment,
                         const ProcessOrderItemSinkDependencies* dependencies) {
  (void)dependencies;
  (void)config;
  return userver::utils::Async(
      "maker-MakeProcessOrderItemSink",
      [context = std::move(context), &environment]() mutable {
        (void)context;
        return std::make_unique<ProcessOrderItemSink>(environment.getLogger());
      });
}

}  // namespace example::order_service::functions
