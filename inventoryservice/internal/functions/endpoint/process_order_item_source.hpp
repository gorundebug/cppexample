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

namespace example::inventory_service::functions {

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
struct ProcessOrderItemSource final {
  using State = std::monostate;

  servicelib::BeginResult<State> beginRequest(
      servicelib::MessageContext context, auto&) const {
    return {std::move(context), {}};
  }

  void consumeMessage(
      servicelib::MessageContext context, auto& stream_context, State&,
      const inventoryserviceapi::processorderitem::ProcessOrderItemRequest&
          request,
      auto result_context, auto& sender) const {
    (void)sender;
    result_context.setResultCallback(
        request.item_id(),
        [](servicelib::MessageContext callback_context,
           auto& callback_stream_context, State&,
           const example::model::types::OrderItemResult& result,
           auto& callback_sender) {
          (void)callback_context;
          (void)callback_stream_context;
          inventoryserviceapi::processorderitem::ProcessOrderItemResponse
              response;
          response.set_available_qty(result.available_qty);
          response.set_reserved(result.reserved);
          response.set_status(result.status);
          callback_sender.send(std::move(response));
          return true;
        });

    stream_context.collect(std::move(context), example::model::types::OrderItem{
                                                   request.order_id(),
                                                   request.item_id(),
                                                   request.sku(),
                                                   request.quantity(),
                                                   0.0,
                                               });
  }

  std::string getMessageId(
      servicelib::MessageContext context, auto& stream_context, State&,
      const example::model::types::OrderItemResult& result) const {
    (void)context;
    (void)stream_context;
    return result.item_id;
  }

  void eof(servicelib::MessageContext, auto&, State&) const noexcept {}

  void endRequest(servicelib::MessageContext, auto&, std::exception_ptr error,
                  State&) const {
    if (error) std::rethrow_exception(error);
  }
};

struct ProcessOrderItemSourceDependencies {};

inline userver::engine::TaskWithResult<std::unique_ptr<ProcessOrderItemSource>>
MakeProcessOrderItemSource(
    servicelib::Context context,
    const servicelib::config::GrpcEndpointConfig& config,
    servicelib::IServiceEnvironment& environment,
    const ProcessOrderItemSourceDependencies* dependencies) {
  (void)dependencies;
  (void)config;
  return userver::utils::Async(
      "maker-MakeProcessOrderItemSource",
      [context = std::move(context), &environment]() mutable {
        (void)context;
        (void)environment;
        return std::make_unique<ProcessOrderItemSource>();
      });
}

}  // namespace example::inventory_service::functions
