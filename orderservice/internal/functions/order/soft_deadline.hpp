#pragma once

#include <algorithm>
#include <atomic>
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

#include <orderservice/internal/types/order.hpp>

namespace example::order_service::functions {

// User-owned callable. Its operator is checked by servicelib::StreamFunction
// when the generated stream graph binds it to an operator.
struct SoftDeadline final {
  SoftDeadline() : SoftDeadline(std::chrono::steady_clock::duration::zero()) {}

  explicit SoftDeadline(std::chrono::steady_clock::duration margin)
      : margin_(std::make_shared<
                std::atomic<std::chrono::steady_clock::duration::rep>>(
            margin.count())) {}

  std::chrono::steady_clock::duration operator()(
      servicelib::MessageContext context, servicelib::IStream& stream,
      const example::order_service::types::Order& value) const {
    (void)value;
    (void)stream;
    const auto margin = std::chrono::steady_clock::duration{
        margin_->load(std::memory_order_relaxed)};
    if (!context.deadline()) {
      return margin;
    }
    const auto remaining =
        *context.deadline() - std::chrono::steady_clock::now() - margin;
    return std::max(remaining, std::chrono::steady_clock::duration::zero());
  }

  // Drops the order: the timeout branch already handles it, or it is stale.
  void delayError(servicelib::MessageContext, servicelib::IStream&,
                  const example::order_service::types::Order&,
                  std::exception_ptr, auto&&) const {}

  void observe(servicelib::IServiceEnvironment& environment, int id) {
    auto parse = [id](auto snapshot) {
      const auto cfg = snapshot->GetStreamConfigByID(id);
      const auto* delay =
          cfg ? cfg->template As<servicelib::config::DelayStreamConfig>()
              : nullptr;
      if (!delay)
        throw std::invalid_argument("delay stream missing or changed type");
      return std::chrono::duration_cast<std::chrono::steady_clock::duration>(
                 std::chrono::milliseconds{delay->duration})
          .count();
    };
    environment.registerConfigListener(
        {[parse](auto snapshot) -> std::optional<std::string> {
           try {
             (void)parse(snapshot);
             return std::nullopt;
           } catch (const std::exception& error) {
             return error.what();
           }
         },
         [state = margin_, parse](auto snapshot) {
           state->store(parse(snapshot), std::memory_order_relaxed);
         }});
  }

 private:
  std::shared_ptr<std::atomic<std::chrono::steady_clock::duration::rep>>
      margin_;
};

struct SoftDeadlineDependencies {};

inline userver::engine::TaskWithResult<std::unique_ptr<SoftDeadline>>
MakeSoftDeadline(servicelib::Context context,
                 const servicelib::config::DelayStreamConfig& config,
                 servicelib::IServiceEnvironment& environment,
                 const SoftDeadlineDependencies* dependencies) {
  (void)config;
  (void)dependencies;
  return userver::utils::Async(
      "maker-MakeSoftDeadline",
      [context = std::move(context), config, &environment]() mutable {
        (void)context;
        (void)environment;
        auto result = std::make_unique<SoftDeadline>(
            std::chrono::milliseconds{config.duration});
        result->observe(environment, config.id);
        return result;
      });
}

}  // namespace example::order_service::functions
