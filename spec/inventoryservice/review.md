# Review: review

- [x] SA-LIFECYCLE-001 — `inventoryService` — ok — `graph/example.generated.yaml:1433` "name: Inventory Service" / `inventoryservice/cmd/service/main.cpp:165` "return userver::utils::DaemonMain(argc, argv, components);" / `inventoryservice/internal/app/service.generated.cpp:227` "service_->stop(lifecycle_context_);" — `subject:fc793f44f08a rule:10afe2a8a230`
- [x] SA-ERROR-002 — `inventoryservice/code/cmd/service/main.cpp` — ok — `inventoryservice/cmd/service/main.cpp:167` "std::cerr << error.what() << '\\n';" — `subject:1a5fb7210e3f rule:c3948681de40`
