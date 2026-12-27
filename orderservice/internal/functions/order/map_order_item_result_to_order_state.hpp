#pragma once

#include <chrono>
#include <cstddef>
#include <ctime>
#include <iomanip>
#include <memory>
#include <sstream>
#include <stdexcept>
#include <string>
#include <tuple>
#include <utility>
#include <vector>

#include <userver/engine/task/task_with_result.hpp>
#include <userver/utils/async.hpp>

#include <servicelib/runtime/base.hpp>
#include <servicelib/runtime/config/stream_types.hpp>
#include <servicelib/runtime/context.hpp>
#include <servicelib/runtime/environment/environment.hpp>

#include <example/model/types/order_item_result.hpp>
#include <orderservice/internal/types/order_state.hpp>

namespace example::order_service::functions {

// User-owned callable. Its operator is checked by servicelib::StreamFunction
// when the generated stream graph binds it to an operator.
struct MapOrderItemResultToOrderState final {
  template <typename Output>
  void operator()(servicelib::MessageContext context,
                  servicelib::IStream& stream,
                  const example::model::types::OrderItemResult& value,
                  Output&& out) const {
    (void)stream;
    out.out(std::move(context),
            example::order_service::types::OrderState{
                value.order_id,
                value.reserved ? "CONFIRMED" : "PARTIALLY_CONFIRMED",
                {value},
                0.0,
                nowString(),
            });
  }

 private:
  static std::string nowString() {
    const auto now =
        std::chrono::system_clock::to_time_t(std::chrono::system_clock::now());
    std::tm value{};
#if defined(_WIN32)
    gmtime_s(&value, &now);
#else
    gmtime_r(&now, &value);
#endif
    std::ostringstream output;
    output << std::put_time(&value, "%Y-%m-%dT%H:%M:%SZ");
    return output.str();
  }
};

struct MapOrderItemResultToOrderStateDependencies {};

inline userver::engine::TaskWithResult<
    std::unique_ptr<MapOrderItemResultToOrderState>>
MakeMapOrderItemResultToOrderState(
    servicelib::Context context,
    const servicelib::config::MapStreamConfig& config,
    servicelib::IServiceEnvironment& environment,
    const MapOrderItemResultToOrderStateDependencies* dependencies) {
  (void)config;
  (void)dependencies;
  return userver::utils::Async(
      "maker-MakeMapOrderItemResultToOrderState",
      [context = std::move(context), &environment]() mutable {
        (void)context;
        (void)environment;
        return std::make_unique<MapOrderItemResultToOrderState>();
      });
}

}  // namespace example::order_service::functions
