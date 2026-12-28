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
#include <servicelib/runtime/consumer.hpp>
#include <servicelib/runtime/context.hpp>
#include <servicelib/runtime/environment/environment.hpp>

#include <analyticsservice/internal/types/analytics_event.hpp>

namespace example::analytics_service::functions {

// Increment the cycle counter while preserving the analytics event identity.
//
// User-owned callable. Its operator is checked by servicelib::StreamFunction
// when the generated stream graph binds it to an operator.
struct AdvanceCycleAnalytics final {
  template <typename Output>
  void operator()(
      servicelib::MessageContext context, servicelib::IStream& stream,
      const example::analytics_service::types::AnalyticsEvent& value,
      Output&& out) const {
    (void)stream;
    auto next = value;
    ++next.value;
    std::forward<Output>(out).out(std::move(context), std::move(next));
  }
};

struct AdvanceCycleAnalyticsDependencies {};

inline userver::engine::TaskWithResult<std::unique_ptr<AdvanceCycleAnalytics>>
MakeAdvanceCycleAnalytics(
    servicelib::Context context,
    const servicelib::config::MapStreamConfig& config,
    servicelib::IServiceEnvironment& environment,
    const AdvanceCycleAnalyticsDependencies* dependencies) {
  (void)config;
  (void)dependencies;
  return userver::utils::Async(
      "make-advance_cycle_analytics",
      [context = std::move(context), &environment]() mutable {
        (void)context;
        (void)environment;

        return std::make_unique<AdvanceCycleAnalytics>();
      });
}

}  // namespace example::analytics_service::functions
