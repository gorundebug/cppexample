#pragma once

#include <chrono>
#include <atomic>
#include <memory>
#include <cstddef>
#include <cstdint>
#include <stdexcept>
#include <tuple>
#include <utility>
#include <vector>

#include <userver/engine/task/task_with_result.hpp>
#include <userver/utils/async.hpp>

#include <servicelib/runtime/context.hpp>
#include <servicelib/runtime/base.hpp>
#include <servicelib/runtime/config/stream_types.hpp>
#include <servicelib/runtime/environment/environment.hpp>

#include <example/model/types/order_processed.hpp>


namespace example::analytics_service::functions {

// User-owned callable. Its operator is checked by servicelib::StreamFunction
// when the generated stream graph binds it to an operator.
struct CountOrderProcessed final {
  CountOrderProcessed() : state_(std::make_shared<State>()) {}

  template <typename Output, typename ErrorOutput>
  void operator()(servicelib::MessageContext context,
                  servicelib::IStream& stream,
                  const example::model::types::OrderProcessed& value,
                  Output&& out,
                  ErrorOutput&& errors) const {
    (void)stream;
    (void)errors;
    auto& counter = value.status == "CONFIRMED" ? state_->successful
                                                  : state_->unsuccessful;
    counter.fetch_add(1, std::memory_order_relaxed);
    out.out(std::move(context), value);
  }

 private:
  struct State final {
    std::atomic<std::uint64_t> successful{0};
    std::atomic<std::uint64_t> unsuccessful{0};
  };
  std::shared_ptr<State> state_;
};

struct CountOrderProcessedDependencies {};

inline userver::engine::TaskWithResult<std::unique_ptr<CountOrderProcessed>> MakeCountOrderProcessed(
    servicelib::Context context, const servicelib::config::ProcessStreamConfig& config, servicelib::IServiceEnvironment& environment,
    const CountOrderProcessedDependencies* dependencies) {
  (void)config;
  (void)dependencies;
  return userver::utils::Async(
      "maker-MakeCountOrderProcessed", [context = std::move(context), &environment]() mutable {
  (void)context; (void)environment;
  return std::make_unique<CountOrderProcessed>();
      });
}

}  // namespace example::analytics_service::functions
