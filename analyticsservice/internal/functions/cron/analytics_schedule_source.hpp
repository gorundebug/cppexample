#pragma once

#include <memory>
#include <utility>

#include <userver/engine/task/task_with_result.hpp>
#include <userver/utils/async.hpp>

#include <servicelib/runtime/common.hpp>
#include <servicelib/runtime/config/endpoint_types.hpp>
#include <servicelib/runtime/environment/environment.hpp>
#include <servicelib/runtime/schedule.hpp>

#include <example/model/types/automation_job.hpp>


namespace example::analytics_service::functions {

struct AnalyticsScheduleSource final {
  template <typename Output>
  void operator()(servicelib::MessageContext context,
                  const servicelib::ScheduleTrigger& trigger,
                  Output&& out) const {
    std::forward<Output>(out).out(
        std::move(context),
        "analytics:" + trigger.scheduleId + ":" + trigger.triggerId);
  }
};

struct AnalyticsScheduleSourceDependencies {};

inline userver::engine::TaskWithResult<std::unique_ptr<AnalyticsScheduleSource>> MakeAnalyticsScheduleSource(
    servicelib::Context context, servicelib::IServiceEnvironment& environment,
    const auto& config,
    const AnalyticsScheduleSourceDependencies* dependencies) {
  (void)dependencies;
  (void)config;
  return userver::utils::Async(
      "maker-MakeAnalyticsScheduleSource", [context = std::move(context), &environment]() mutable {
  (void)context;

  (void)environment;
  return std::make_unique<AnalyticsScheduleSource>();
      });
}

}  // namespace example::analytics_service::functions
