#pragma once

#include <chrono>
#include <cstddef>
#include <exception>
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

#include <analyticsservice/internal/functions/log_error.hpp>
#include <analyticsservice/internal/types/analytics_event.hpp>
#include <analyticsservice/internal/types/analytics_key.hpp>
#include <analyticsservice/internal/types/analytics_result.hpp>

namespace example::analytics_service::functions {

// Join matching order and payment analytics events and emit their combined
// total.
//
// User-owned callable. Its operator is checked by servicelib::StreamFunction
// when the generated stream graph binds it to an operator.
struct JoinOrderPaymentAnalytics final {
  explicit JoinOrderPaymentAnalytics(servicelib::log::Logger& logger)
      : logger_(&logger) {}

  template <typename Output>
  bool operator()(
      servicelib::MessageContext context, servicelib::IStream& stream,
      std::string& key,
      std::pair<std::vector<example::analytics_service::types::AnalyticsEvent>,
                std::vector<example::analytics_service::types::AnalyticsEvent>>&
          values,
      Output&& out, std::exception_ptr error) const {
    if (error) {
      LogError(*logger_, "join of order and payment failed", error);
      return false;
    }
    (void)stream;
    if (values.first.empty() || values.second.empty()) return false;
    std::forward<Output>(out).out(
        std::move(context),
        example::analytics_service::types::AnalyticsResult{
            key, values.first.front().value + values.second.front().value,
            "join"});
    return true;
  }

 private:
  // Owned by the environment, which outlives the function.
  servicelib::log::Logger* logger_;
};

struct JoinOrderPaymentAnalyticsDependencies {};

inline userver::engine::TaskWithResult<
    std::unique_ptr<JoinOrderPaymentAnalytics>>
MakeJoinOrderPaymentAnalytics(
    servicelib::Context context,
    const servicelib::config::JoinStreamConfig& config,
    servicelib::IServiceEnvironment& environment,
    const JoinOrderPaymentAnalyticsDependencies* dependencies) {
  (void)config;
  (void)dependencies;
  return userver::utils::Async(
      "make-join_order_payment_analytics",
      [context = std::move(context), &environment]() mutable {
        (void)context;

        return std::make_unique<JoinOrderPaymentAnalytics>(
            environment.getLogger());
      });
}

}  // namespace example::analytics_service::functions
