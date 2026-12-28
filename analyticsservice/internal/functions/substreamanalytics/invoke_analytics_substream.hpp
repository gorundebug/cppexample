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
#include <servicelib/runtime/common.hpp>
#include <servicelib/runtime/config/stream_types.hpp>
#include <servicelib/runtime/consumer.hpp>
#include <servicelib/runtime/context.hpp>
#include <servicelib/runtime/environment/environment.hpp>

#include <analyticsservice/internal/types/analytics_event.hpp>
#include <analyticsservice/internal/types/analytics_result.hpp>

namespace example::analytics_service::functions {

// Invoke the service-local analytics SubStream and emit its returned result.
//
// User-owned callable. Its operator is checked by servicelib::StreamFunction
// when the generated stream graph binds it to an operator.
struct InvokeAnalyticsSubstream final {
  using Event = example::analytics_service::types::AnalyticsEvent;
  using Result = example::analytics_service::types::AnalyticsResult;

  explicit InvokeAnalyticsSubstream(
      std::shared_ptr<servicelib::ISubStream<Event, Result>> substream)
      : substream_(std::move(substream)) {}

  template <typename Output>
  void operator()(
      servicelib::MessageContext context, servicelib::IStream& stream,
      const example::analytics_service::types::AnalyticsEvent& value,
      Output&& out) const {
    (void)stream;
    substream_->consume(
        std::move(context), servicelib::Payload<Event>::make(value),
        std::make_shared<servicelib::SubStreamCollectorFunc<Result>>(
            [&out](servicelib::MessageContext result_context,
                   const Result& result) {
              out.out(std::move(result_context), result);
              return true;
            }));
  }

 private:
  std::shared_ptr<servicelib::ISubStream<Event, Result>> substream_;
};

struct InvokeAnalyticsSubstreamDependencies {
  std::shared_ptr<servicelib::ISubStream<InvokeAnalyticsSubstream::Event,
                                         InvokeAnalyticsSubstream::Result>>
      analyzeAnalyticsSubstream;
};

inline userver::engine::TaskWithResult<
    std::unique_ptr<InvokeAnalyticsSubstream>>
MakeInvokeAnalyticsSubstream(
    servicelib::Context context,
    const servicelib::config::MapStreamConfig& config,
    servicelib::IServiceEnvironment& environment,
    const InvokeAnalyticsSubstreamDependencies* dependencies) {
  (void)config;
  auto substream =
      dependencies ? dependencies->analyzeAnalyticsSubstream : nullptr;
  return userver::utils::Async(
      "make-invoke_analytics_substream",
      [context = std::move(context), &environment,
       substream = std::move(substream)]() mutable {
        (void)context;
        (void)environment;

        if (!substream) {
          throw std::invalid_argument("analytics SubStream is required");
        }
        return std::make_unique<InvokeAnalyticsSubstream>(std::move(substream));
      });
}

}  // namespace example::analytics_service::functions
