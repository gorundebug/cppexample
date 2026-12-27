#include <memory>

#include <userver/utils/async.hpp>

#include "analyticsservice/internal/app/service.hpp"
#include "analyticsservice/internal/functions/substreamanalytics/invoke_analytics_substream.hpp"

namespace example::analytics_service::app {

void Service::customMakersInit(servicelib::Context context) {
  (void)context;
  makers_.invoke_analytics_substream =
      [substream = getAnalyzeAnalyticsSubstreamSubStream()](
          servicelib::Context context,
          const servicelib::config::MapStreamConfig& config,
          servicelib::IServiceEnvironment& environment) {
        const functions::InvokeAnalyticsSubstreamDependencies dependencies{
            .analyzeAnalyticsSubstream = substream};
        return functions::MakeInvokeAnalyticsSubstream(
            std::move(context), config, environment, &dependencies);
      };
}

void Service::customFunctionsInit(servicelib::Context context) {
  (void)context;
  // Add only explicit post-construction customization here.
}
void Service::serviceInit(servicelib::Context) {}
void Service::serviceStarted(servicelib::Context) {}
void Service::serviceStopping(servicelib::Context) noexcept {}

}  // namespace example::analytics_service::app
