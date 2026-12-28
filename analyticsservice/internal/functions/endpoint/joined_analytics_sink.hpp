#pragma once

#include <exception>
#include <memory>
#include <stdexcept>
#include <string>
#include <utility>
#include <variant>

#include <userver/engine/task/task_with_result.hpp>
#include <userver/utils/async.hpp>

#include <servicelib/datasink/localsink/custom.hpp>
#include <servicelib/runtime/common.hpp>
#include <servicelib/runtime/config/endpoint_types.hpp>
#include <servicelib/runtime/environment/environment.hpp>

#include <analyticsservice/internal/types/analytics_result.hpp>

namespace example::analytics_service::functions {

// Accept only the two-way join results with key high-value and total 30 or key
// standard and total 3; return an error for any other result.
struct JoinedAnalyticsSink final {
  using State = std::monostate;

  servicelib::BeginResult<State> beginRequest(
      servicelib::MessageContext context, auto&) const {
    return {std::move(context), {}};
  }

  void consumeMessage(
      servicelib::MessageContext, auto&, State&,
      const example::analytics_service::types::AnalyticsResult& value) const {
    const auto expected = value.key == "high-value" ? 30
                          : value.key == "standard" ? 3
                                                    : -1;
    if (value.kind != "join" || value.total != expected) {
      throw std::runtime_error("unexpected joined analytics result");
    }
  }

  void endRequest(servicelib::MessageContext, auto&, std::exception_ptr,
                  State&) const noexcept {}
};

struct JoinedAnalyticsSinkDependencies {};

inline userver::engine::TaskWithResult<std::unique_ptr<JoinedAnalyticsSink>>
MakeJoinedAnalyticsSink(servicelib::Context context,
                        const servicelib::config::CustomEndpointConfig& config,
                        servicelib::IServiceEnvironment& environment,
                        const JoinedAnalyticsSinkDependencies* dependencies) {
  (void)dependencies;
  (void)config;
  return userver::utils::Async(
      "make-joined_analytics_sink",
      [context = std::move(context), &environment]() mutable {
        (void)context;

        (void)environment;
        return std::make_unique<JoinedAnalyticsSink>();
      });
}

}  // namespace example::analytics_service::functions
