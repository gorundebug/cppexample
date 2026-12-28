#pragma once

#include <memory>
#include <utility>
#include <variant>

#include <userver/engine/task/task_with_result.hpp>
#include <userver/utils/async.hpp>

#include <servicelib/runtime/common.hpp>
#include <servicelib/runtime/config/endpoint_types.hpp>
#include <servicelib/runtime/environment/environment.hpp>
#include <servicelib/runtime/schedule.hpp>

#include <example/model/types/automation_job.hpp>

namespace example::analytics_service::functions {

// Create an analytics job message for the local scheduled firing: the word
// analytics, the schedule ID and the trigger ID, joined by colons.
struct AnalyticsScheduleSource final {
  using State = std::monostate;

  servicelib::BeginResult<State> beginRequest(
      servicelib::MessageContext context, auto&) const {
    return servicelib::BeginResult<State>{std::move(context), {}};
  }

  void consumeMessage(servicelib::MessageContext context, auto& sc, State&,
                      const servicelib::ScheduleTrigger& trigger) const {
    sc.collect(std::move(context),
               "analytics:" + trigger.scheduleId + ":" + trigger.triggerId);
  }

  void endRequest(servicelib::MessageContext, auto&, std::exception_ptr,
                  State&) const {}
};

struct AnalyticsScheduleSourceDependencies {};

inline userver::engine::TaskWithResult<std::unique_ptr<AnalyticsScheduleSource>>
MakeAnalyticsScheduleSource(
    servicelib::Context context,
    const servicelib::config::CronEndpointConfig& config,
    servicelib::IServiceEnvironment& environment,
    const AnalyticsScheduleSourceDependencies* dependencies) {
  (void)dependencies;
  (void)config;
  return userver::utils::Async(
      "maker-MakeAnalyticsScheduleSource",
      [context = std::move(context), &environment]() mutable {
        (void)context;

        (void)environment;
        return std::make_unique<AnalyticsScheduleSource>();
      });
}

}  // namespace example::analytics_service::functions
