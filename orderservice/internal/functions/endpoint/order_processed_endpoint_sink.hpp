#pragma once

#include <exception>
#include <memory>
#include <stdexcept>
#include <string>
#include <utility>
#include <variant>

#include <userver/engine/task/task_with_result.hpp>
#include <userver/formats/json/serialize.hpp>
#include <userver/formats/json/value_builder.hpp>
#include <userver/utils/async.hpp>

#include <servicelib/datasink/kafka/userver.hpp>
#include <servicelib/runtime/common.hpp>
#include <servicelib/runtime/config/endpoint_types.hpp>
#include <servicelib/runtime/environment/environment.hpp>

#include <example/model/types/order_processed.hpp>
#include <orderservice/internal/functions/log_error.hpp>

namespace example::order_service::functions {

// Exchange at-least-once OrderProcessed events keyed by order ID for
// partitioning. Include a stable event ID so consumers can recognize
// redelivery of the same result.
// Producers include the final status, processing time, total and confirmed
// item counts, and a failure reason for unsuccessful orders.
// Consumers decode the event and mark its Kafka message processed only after
// the pipeline handles it successfully.
struct OrderProcessedEndpointSink final {
  using State = std::monostate;

  explicit OrderProcessedEndpointSink(servicelib::log::Logger& logger)
      : logger_(&logger) {}

  servicelib::BeginResult<State> beginRequest(
      servicelib::MessageContext context, auto&) const {
    return {std::move(context), {}};
  }

  void consumeMessage(
      servicelib::MessageContext, auto&, State&,
      const example::model::types::OrderProcessed& value,
      servicelib::datasink::kafka::SinkMessage<std::monostate>& message) const {
    message.key = value.order_id;
    message.value = userver::formats::json::ToString(
        userver::formats::json::ValueBuilder{value}.ExtractValue());
    message.send([logger = logger_](const auto& delivery) {
      if (delivery.error)
        LogError(*logger, "order event was not delivered", delivery.error);
      return std::monostate{};
    });
  }

  void endRequest(servicelib::MessageContext, auto&, std::exception_ptr,
                  State&) const noexcept {}

 private:
  // Owned by the environment, which outlives the function.
  servicelib::log::Logger* logger_;
};

struct OrderProcessedEndpointSinkDependencies {};

inline userver::engine::TaskWithResult<
    std::unique_ptr<OrderProcessedEndpointSink>>
MakeOrderProcessedEndpointSink(
    servicelib::Context context,
    const servicelib::config::KafkaEndpointConfig& config,
    servicelib::IServiceEnvironment& environment,
    const OrderProcessedEndpointSinkDependencies* dependencies) {
  (void)dependencies;
  (void)config;
  return userver::utils::Async(
      "maker-MakeOrderProcessedEndpointSink",
      [context = std::move(context), &environment]() mutable {
        (void)context;
        return std::make_unique<OrderProcessedEndpointSink>(
            environment.getLogger());
      });
}

}  // namespace example::order_service::functions
