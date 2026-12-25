# Review: review

- [x] SA-LIFECYCLE-001 — `orderService` — ok — `graph/example.generated.yaml:1549` "name: Order Service" / `orderservice/cmd/service/main.cpp:160` "return userver::utils::DaemonMain(argc, argv, components);" / `orderservice/internal/app/service.generated.cpp:213` "OrderServiceComponent::~OrderServiceComponent() { service_->stop(lifecycle_context_); }" — `subject:de46b64dc112 rule:10afe2a8a230`
- [x] SA-MODEL-008 — `orderServiceApi/processOrder` — ok — `graph/example.generated.yaml:188` "processOrder:" / `graph/example.generated.yaml:198` "httpMethodType: POST" / `graph/example.generated.yaml:1606` "type: Input" — `subject:ca2a275bbfdc rule:3407e4564e3d`
