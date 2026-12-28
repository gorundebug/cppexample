#pragma once

#include <initializer_list>
#include <string>
#include <string_view>
#include <vector>

#include <servicelib/runtime/environment/log/log.hpp>

namespace example::analytics_service::functions::test {

// Keeps the errors that the tested function reports.
class RecordingLogger final : public servicelib::log::Logger {
 public:
  using Fields = std::initializer_list<servicelib::log::Field>;

  void debug(std::string_view, Fields) override {}
  void info(std::string_view, Fields) override {}
  void warn(std::string_view, Fields) override {}
  void error(std::string_view, Fields fields) override {
    for (const auto& field : fields) errors.push_back(field.stringValue());
  }

  std::vector<std::string> errors;
};

}  // namespace example::analytics_service::functions::test
