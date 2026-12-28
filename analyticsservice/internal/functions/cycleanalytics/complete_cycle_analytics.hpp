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

// Keep the terminal analytics event once its cycle counter reaches three.
//
// User-owned callable. Its operator is checked by servicelib::StreamFunction
// when the generated stream graph binds it to an operator.
struct CompleteCycleAnalytics final {
  bool operator()(
      servicelib::MessageContext context, servicelib::IStream& stream,
      const example::analytics_service::types::AnalyticsEvent& value) const {
    (void)context;
    (void)stream;
    return value.value >= 3;
  }
};

struct CompleteCycleAnalyticsDependencies {};

inline userver::engine::TaskWithResult<std::unique_ptr<CompleteCycleAnalytics>>
MakeCompleteCycleAnalytics(
    servicelib::Context context,
    const servicelib::config::FilterStreamConfig& config,
    servicelib::IServiceEnvironment& environment,
    const CompleteCycleAnalyticsDependencies* dependencies) {
  (void)config;
  (void)dependencies;
  return userver::utils::Async(
      "make-complete_cycle_analytics",
      [context = std::move(context), &environment]() mutable {
        (void)context;
        (void)environment;

        return std::make_unique<CompleteCycleAnalytics>();
      });
}

}  // namespace example::analytics_service::functions
