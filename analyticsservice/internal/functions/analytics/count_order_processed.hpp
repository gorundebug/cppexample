#pragma once

#include <chrono>
#include <cstddef>
#include <cstdint>
#include <deque>
#include <memory>
#include <mutex>
#include <stdexcept>
#include <tuple>
#include <unordered_set>
#include <utility>
#include <vector>

#include <userver/engine/task/task_with_result.hpp>
#include <userver/utils/async.hpp>

#include <servicelib/runtime/base.hpp>
#include <servicelib/runtime/config/stream_types.hpp>
#include <servicelib/runtime/context.hpp>
#include <servicelib/runtime/environment/environment.hpp>

#include <example/model/types/order_processed.hpp>

namespace example::analytics_service::functions {

// Count successful and unsuccessful order result events using the event ID to
// recognize redelivery, then return every event unchanged for acknowledgement.
//
// Identities are kept in a local FIFO window of 65536; eviction, restart or
// partition reassignment may recount older events.
// User-owned callable. Its operator is checked by servicelib::StreamFunction
// when the generated stream graph binds it to an operator.
struct CountOrderProcessed final {
  CountOrderProcessed(
      std::unique_ptr<servicelib::metrics::Int64Counter> successful,
      std::unique_ptr<servicelib::metrics::Int64Counter> unsuccessful)
      : successful_(std::move(successful)),
        unsuccessful_(std::move(unsuccessful)) {}

  template <typename Output, typename ErrorOutput>
  void operator()(servicelib::MessageContext context,
                  servicelib::IStream& stream,
                  const example::model::types::OrderProcessed& value,
                  Output&& out, ErrorOutput&& errors) const {
    (void)stream;
    (void)errors;
    {
      std::scoped_lock lock(mutex_);
      if (seen_.insert(value.event_id).second) {
        if (recent_.size() == 65536) {
          seen_.erase(recent_.front());
          recent_.pop_front();
        }
        recent_.push_back(value.event_id);
        auto& counter =
            value.status == "CONFIRMED" ? successful_ : unsuccessful_;
        counter->inc();
      }
    }
    out.out(std::move(context), value);
  }

 private:
  mutable std::mutex mutex_;
  mutable std::unordered_set<std::string> seen_;
  mutable std::deque<std::string> recent_;
  std::unique_ptr<servicelib::metrics::Int64Counter> successful_;
  std::unique_ptr<servicelib::metrics::Int64Counter> unsuccessful_;
};

struct CountOrderProcessedDependencies {};

inline userver::engine::TaskWithResult<std::unique_ptr<CountOrderProcessed>>
MakeCountOrderProcessed(servicelib::Context context,
                        const servicelib::config::ProcessStreamConfig& config,
                        servicelib::IServiceEnvironment& environment,
                        const CountOrderProcessedDependencies* dependencies) {
  (void)config;
  (void)dependencies;
  return userver::utils::Async(
      "maker-MakeCountOrderProcessed",
      [context = std::move(context), &environment]() mutable {
        (void)context;
        auto metrics = environment.getMetrics().scope("analytics", {});
        return std::make_unique<CountOrderProcessed>(
            metrics->counter("orders_total",
                             "Distinct order result events observed by result "
                             "(recent ID window)",
                             {{"result", "successful"}}),
            metrics->counter("orders_total",
                             "Distinct order result events observed by result "
                             "(recent ID window)",
                             {{"result", "unsuccessful"}}));
      });
}

}  // namespace example::analytics_service::functions
