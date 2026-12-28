#pragma once

#include <exception>
#include <memory>
#include <optional>
#include <stdexcept>
#include <string>
#include <utility>
#include <variant>

#include <userver/engine/task/task_with_result.hpp>
#include <userver/formats/json/serialize.hpp>
#include <userver/utils/async.hpp>

#include <servicelib/datasource/kafka/userver.hpp>
#include <servicelib/runtime/common.hpp>
#include <servicelib/runtime/config/endpoint_types.hpp>
#include <servicelib/runtime/environment/environment.hpp>

#include <example/model/types/order_processed.hpp>

namespace example::analytics_service::functions {

// Exchange at-least-once OrderProcessed events keyed by order ID for
// partitioning. Include a stable event ID so consumers can recognize
// redelivery of the same result.
// Producers include the final status, processing time, total and confirmed
// item counts, and a failure reason for unsuccessful orders.
// Consumers decode the event and mark its Kafka message processed only after
// the pipeline handles it successfully.
struct OrderProcessedEndpointSource final {
  using State = std::monostate;

  // No externally restored durable state: retain broker-managed positions.
  std::optional<servicelib::datasource::kafka::CheckpointOffsets>
  restoreCheckpoint(servicelib::MessageContext, auto&) const {
    return std::nullopt;
  }

  int concurrency(auto&) const noexcept { return 0; }

  void onError(servicelib::MessageContext context, auto& stream,
               std::exception_ptr error) const {
    stream.collectError(std::move(context), std::move(error));
  }

  servicelib::BeginResult<State> beginRequest(
      servicelib::MessageContext context, auto&) const {
    return {std::move(context), {}};
  }

  void consumeMessage(
      servicelib::MessageContext context, auto& stream, State&,
      const servicelib::datasource::kafka::ConsumerMessage& message,
      auto result) const {
    auto value = userver::formats::json::FromString(message.value())
                     .template As<example::model::types::OrderProcessed>();
    if (value.event_id.empty())
      throw std::invalid_argument("order processed event ID is required");
    const auto message_id = value.event_id;
    result.setResultCallback(
        message_id, [message, result](servicelib::MessageContext, auto&, State&,
                                      const auto&) mutable {
          message.commit();
          result.done();
          return true;
        });
    stream.collect(std::move(context), std::move(value));
  }

  std::string getMessageId(
      servicelib::MessageContext, auto&, State&,
      const example::model::types::OrderProcessed& value) const {
    return value.event_id;
  }

  void endRequest(servicelib::MessageContext, auto&, std::exception_ptr,
                  State&) const noexcept {}
};

struct OrderProcessedEndpointSourceDependencies {};

inline userver::engine::TaskWithResult<
    std::unique_ptr<OrderProcessedEndpointSource>>
MakeOrderProcessedEndpointSource(
    servicelib::Context context,
    const servicelib::config::KafkaEndpointConfig& config,
    servicelib::IServiceEnvironment& environment,
    const OrderProcessedEndpointSourceDependencies* dependencies) {
  (void)dependencies;
  (void)config;
  return userver::utils::Async(
      "maker-MakeOrderProcessedEndpointSource",
      [context = std::move(context), &environment]() mutable {
        (void)context;
        (void)environment;
        return std::make_unique<OrderProcessedEndpointSource>();
      });
}

}  // namespace example::analytics_service::functions
