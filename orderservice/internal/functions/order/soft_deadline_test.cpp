#include <chrono>
#include <exception>
#include <memory>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <vector>

#include <gtest/gtest.h>
#include <userver/utest/utest.hpp>

#include <servicelib/runtime/testlog/testlog.hpp>
#include <servicelib/runtime/testmetrics/testmetrics.hpp>

#include "orderservice/internal/functions/order/soft_deadline.hpp"
#include "orderservice/internal/functions/test_log.hpp"
#include "orderservice/internal/functions/test_stream.hpp"

namespace example::order_service::functions {

TEST(SoftDeadline, DefaultHasZeroMarginWithoutRequestDeadline) {
  test::RecordingLogger logger;
  SoftDeadline function{logger, std::chrono::steady_clock::duration::zero()};
  test::Stream stream;
  EXPECT_EQ(function(servicelib::MessageContext{}, stream,
                     example::order_service::types::Order{}),
            std::chrono::steady_clock::duration::zero());
}

TEST(SoftDeadline, UsesConfiguredMarginWithoutRequestDeadline) {
  using namespace std::chrono_literals;
  test::RecordingLogger logger;
  SoftDeadline function{logger, 125ms};
  test::Stream stream;
  const auto delay = function(servicelib::MessageContext{}, stream,
                              example::order_service::types::Order{});
  EXPECT_EQ(delay, 125ms);
}

TEST(SoftDeadline, FiresBeforeRequestDeadline) {
  using namespace std::chrono_literals;
  test::RecordingLogger logger;
  SoftDeadline function{logger, 100ms};
  test::Stream stream;
  const auto context = servicelib::MessageContext{}.withDeadline(
      std::chrono::steady_clock::now() + 500ms);
  const auto delay =
      function(context, stream, example::order_service::types::Order{});
  EXPECT_GE(delay, 350ms);
  EXPECT_LE(delay, 400ms);
}

TEST(SoftDeadline, NeverWaitsPastTheRequestDeadline) {
  using namespace std::chrono_literals;
  test::RecordingLogger logger;
  SoftDeadline function{logger, 500ms};
  test::Stream stream;
  const auto context = servicelib::MessageContext{}.withDeadline(
      std::chrono::steady_clock::now() + 100ms);
  EXPECT_EQ(function(context, stream, example::order_service::types::Order{}),
            0ms);
}

TEST(SoftDeadline, LogsTheErrorAndDropsTheOrder) {
  test::RecordingLogger logger;
  SoftDeadline function{logger, std::chrono::steady_clock::duration::zero()};
  test::Stream stream;
  int output = 0;
  EXPECT_NO_THROW(function.delayError(
      servicelib::MessageContext{}, stream,
      example::order_service::types::Order{},
      std::make_exception_ptr(std::runtime_error("rejected")), output));
  EXPECT_EQ(logger.errors, std::vector<std::string>{"rejected"});
}

}  // namespace example::order_service::functions

namespace {

using namespace std::chrono_literals;
namespace cfg = servicelib::config;
using example::order_service::functions::SoftDeadline;
namespace test = example::order_service::functions::test;

class DeadlineConfig final : public cfg::IConfig {
 public:
  DeadlineConfig() {
    first.id = 1;
    first.name = "first-deadline";
    first.duration = 125;
    second.id = 2;
    second.name = "second-deadline";
    second.duration = 350;
  }

  std::vector<const cfg::ServiceConfig*> GetServices() const override {
    return {};
  }
  std::vector<cfg::StreamConfigRef> GetStreams() const override {
    return {first, second};
  }
  std::vector<cfg::DataConnectorConfigRef> GetDataConnectors() const override {
    return {};
  }
  std::vector<cfg::EndpointConfigRef> GetEndpoints() const override {
    return {};
  }
  std::vector<const cfg::PoolConfig*> GetPools() const override { return {}; }
  std::vector<const cfg::LinkConfig*> GetLinks() const override { return {}; }
  std::vector<const cfg::ModuleConfig*> GetModules() const override {
    return {};
  }
  std::vector<const cfg::TypeConfig*> GetTypes() const override { return {}; }

  cfg::DelayStreamConfig first;
  cfg::DelayStreamConfig second;
};

class DeadlineEnvironment final : public servicelib::IRuntimeEnvironment {
 public:
  DeadlineEnvironment()
      : runtime_(std::make_shared<const cfg::RuntimeConfig>(config_)) {}

  std::shared_ptr<const cfg::RuntimeConfig> getRuntimeConfigSnapshot()
      const override {
    return runtime_;
  }
  std::shared_ptr<const cfg::ServiceConfig> getServiceConfigSnapshot()
      const override {
    return {};
  }
  servicelib::pool::ITaskPool* getTaskPool(const std::string&) override {
    return nullptr;
  }
  servicelib::pool::IPriorityTaskPool* getPriorityTaskPool(
      const std::string&) override {
    return nullptr;
  }
  servicelib::log::Logger& getLogger() override { return logger_; }
  servicelib::metrics::Metrics& getMetrics() override { return metrics_; }
  servicelib::tracing::Tracing* getTracing() override { return nullptr; }

 private:
  DeadlineConfig config_;
  std::shared_ptr<const cfg::RuntimeConfig> runtime_;
  servicelib::testlog::TestLog logger_;
  servicelib::testmetrics::TestMetrics metrics_;
};

class DeadlineStream final : public servicelib::StreamBase {
 public:
  DeadlineStream(servicelib::IRuntimeEnvironment* environment, size_t id) {
    setConfigId(id);
    setEnv(environment);
  }
  ~DeadlineStream() override = default;

 private:
  size_t buildTopology(servicelib::StreamBuilderContext&, size_t id,
                       std::vector<size_t>*, bool) override {
    return id;
  }
  void verifyTopology(servicelib::StreamVerifyContext&) const override {}
  void printTopology(servicelib::TopologyPrinter&,
                     std::unordered_set<size_t>&) const override {}
};

UTEST(SoftDeadlineConfig, InstancesUseInitialConfigurationAndAcceptedUpdates) {
  DeadlineEnvironment environment;
  DeadlineStream first{&environment, 1};
  DeadlineStream second{&environment, 2};
  test::RecordingLogger logger;
  SoftDeadline firstFunction{logger, 125ms};
  SoftDeadline secondFunction{logger, 350ms};
  firstFunction.observe(environment, 1);
  secondFunction.observe(environment, 2);
  const example::order_service::types::Order order{};

  EXPECT_EQ(firstFunction(servicelib::MessageContext{}, first, order), 125ms);
  EXPECT_EQ(secondFunction(servicelib::MessageContext{}, second, order), 350ms);

  DeadlineConfig updated;
  updated.first.duration = 200;
  updated.second.duration = 400;
  cfg::RuntimeConfigRegistry::Publish(
      std::make_shared<const cfg::RuntimeConfig>(updated));
  EXPECT_EQ(firstFunction(servicelib::MessageContext{}, first, order), 200ms);
  EXPECT_EQ(secondFunction(servicelib::MessageContext{}, second, order), 400ms);
  cfg::RuntimeConfigRegistry::Publish(nullptr);
}

}  // namespace
