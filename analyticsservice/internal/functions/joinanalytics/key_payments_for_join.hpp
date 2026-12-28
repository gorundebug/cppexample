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
#include <analyticsservice/internal/types/analytics_key.hpp>

namespace example::analytics_service::functions {

// Key the payment analytics event by correlation key.
//
// User-owned callable. Its operator is checked by servicelib::StreamFunction
// when the generated stream graph binds it to an operator.
struct KeyPaymentsForJoin final {
  template <typename Output>
  void operator()(
      servicelib::MessageContext context, servicelib::IStream& stream,
      const example::analytics_service::types::AnalyticsEvent& value,
      Output&& out) const {
    (void)stream;
    std::forward<Output>(out).out(std::move(context),
                                  servicelib::make_key_value(value.key, value));
  }
};

struct KeyPaymentsForJoinDependencies {};

inline userver::engine::TaskWithResult<std::unique_ptr<KeyPaymentsForJoin>>
MakeKeyPaymentsForJoin(servicelib::Context context,
                       const servicelib::config::KeyByStreamConfig& config,
                       servicelib::IServiceEnvironment& environment,
                       const KeyPaymentsForJoinDependencies* dependencies) {
  (void)config;
  (void)dependencies;
  return userver::utils::Async(
      "make-key_payments_for_join",
      [context = std::move(context), &environment]() mutable {
        (void)context;
        (void)environment;

        return std::make_unique<KeyPaymentsForJoin>();
      });
}

}  // namespace example::analytics_service::functions
