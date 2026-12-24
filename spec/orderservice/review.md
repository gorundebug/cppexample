# Review: review

- [x] SA-LIFECYCLE-001 — `orderService` — ok — `graph/example.generated.yaml:1550` "name: Order Service" / `orderservice/cmd/service/main.cpp:160` "return userver::utils::DaemonMain(argc, argv, components);" / `orderservice/internal/app/service.generated.cpp:213` "OrderServiceComponent::~OrderServiceComponent() { service_->stop(lifecycle_context_); }" — `subject:6d9da52216df rule:10afe2a8a230`
- [x] SA-MODEL-008 — `orderServiceApi/processOrder` — ok — `graph/example.generated.yaml:188` "processOrder:" / `graph/example.generated.yaml:197` "httpMethodType: POST" / `graph/example.generated.yaml:1612` "type: Input" — `subject:942f729a3f99 rule:3407e4564e3d`
