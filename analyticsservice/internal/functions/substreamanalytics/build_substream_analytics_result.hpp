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
#include <analyticsservice/internal/types/analytics_result.hpp>

namespace example::analytics_service::functions {

// Return a substream analytics result that keeps the event key and has twice
// the event value as its total.
//
// User-owned callable. Its operator is checked by servicelib::StreamFunction
// when the generated stream graph binds it to an operator.
struct BuildSubstreamAnalyticsResult final {
  template <typename Output>
  void operator()(
      servicelib::MessageContext context, servicelib::IStream& stream,
      const example::analytics_service::types::AnalyticsEvent& value,
      Output&& out) const {
    (void)stream;
    std::forward<Output>(out).out(
        std::move(context), example::analytics_service::types::AnalyticsResult{
                                value.key, value.value * 2, "substream"});
  }
};

struct BuildSubstreamAnalyticsResultDependencies {};

inline userver::engine::TaskWithResult<
    std::unique_ptr<BuildSubstreamAnalyticsResult>>
MakeBuildSubstreamAnalyticsResult(
    servicelib::Context context,
    const servicelib::config::MapStreamConfig& config,
    servicelib::IServiceEnvironment& environment,
    const BuildSubstreamAnalyticsResultDependencies* dependencies) {
  (void)config;
  (void)dependencies;
  return userver::utils::Async(
      "make-build_substream_analytics_result",
      [context = std::move(context), &environment]() mutable {
        (void)context;
        (void)environment;

        return std::make_unique<BuildSubstreamAnalyticsResult>();
      });
}

}  // namespace example::analytics_service::functions
