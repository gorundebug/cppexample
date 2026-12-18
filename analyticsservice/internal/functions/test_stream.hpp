#pragma once

#include <utility>
#include <vector>

#include <servicelib/runtime/base.hpp>

namespace example::analytics_service::functions::test {

class Stream final : public servicelib::StreamBase {
 public:
  ~Stream() override = default;

 private:
  size_t buildTopology(servicelib::StreamBuilderContext&, size_t id,
                       std::vector<size_t>*, bool) override {
    return id;
  }

  void verifyTopology(servicelib::StreamVerifyContext&) const override {}

  void printTopology(servicelib::TopologyPrinter&,
                     std::unordered_set<size_t>&) const override {}
};

template <typename T>
struct Collector final {
  std::vector<T> values;
  void out(servicelib::MessageContext, T value) {
    values.push_back(std::move(value));
  }
};

}  // namespace example::analytics_service::functions::test
