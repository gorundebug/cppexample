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
#include <servicelib/runtime/config/stream_types.hpp>
#include <servicelib/runtime/context.hpp>
#include <servicelib/runtime/environment/environment.hpp>

#include <orderservice/internal/types/order.hpp>
#include <orderservice/internal/types/order_state.hpp>

namespace example::order_service::functions {

// User-owned callable. Its operator is checked by servicelib::StreamFunction
// when the generated stream graph binds it to an operator.
struct MapToOrderState final {
  template <typename Output>
  void operator()(servicelib::MessageContext context,
                  servicelib::IStream& stream,
                  const example::order_service::types::Order& value,
                  Output&& out) const {
    (void)stream;
    out.out(std::move(context), example::order_service::types::OrderState{
                                    value.id,
                                    "TIMED_OUT",
                                    {},
                                    value.total_amount,
                                    {},
                                });
  }
};

struct MapToOrderStateDependencies {};

inline userver::engine::TaskWithResult<std::unique_ptr<MapToOrderState>>
MakeMapToOrderState(servicelib::Context context,
                    const servicelib::config::MapStreamConfig& config,
                    servicelib::IServiceEnvironment& environment,
                    const MapToOrderStateDependencies* dependencies) {
  (void)config;
  (void)dependencies;
  return userver::utils::Async(
      "maker-MakeMapToOrderState",
      [context = std::move(context), &environment]() mutable {
        (void)context;
        (void)environment;
        return std::make_unique<MapToOrderState>();
      });
}

}  // namespace example::order_service::functions
