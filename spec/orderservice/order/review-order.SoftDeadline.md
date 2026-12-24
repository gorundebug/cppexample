# Review: SoftDeadline

| Field | Value |
|-------|-------|
| Task | `task-order.SoftDeadline.md` |
| Subject | `orderservice/internal/functions/order/soft_deadline.hpp` |
| Identity | `orderservice/cppUserver/order/SoftDeadline/operator` |

- [x] SA-MAKER-003 — ok — `orderservice/internal/functions/order/soft_deadline.hpp:70` "inline userver::engine::TaskWithResult<std::unique_ptr<SoftDeadline>> MakeSoftDeadline(" / `orderservice/internal/functions/order/soft_deadline.hpp:68` "struct SoftDeadlineDependencies {};" / `orderservice/internal/functions/order/soft_deadline.hpp:80` "return result;" — `subject:2212a40e0111 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/internal/functions/order/soft_deadline.hpp:70` "inline userver::engine::TaskWithResult<std::unique_ptr<SoftDeadline>> MakeSoftDeadline(" / `orderservice/internal/app/makers.generated.cpp:96` "return functions::MakeSoftDeadline(std::move(context), config, environment, nullptr);" — `subject:2212a40e0111 rule:dbc8eaff63e2`
- [x] SA-CONFIG-002 — ok — `orderservice/internal/functions/order/soft_deadline.hpp:58` "try { (void)parse(snapshot); return std::nullopt; }" / `orderservice/internal/functions/order/soft_deadline.hpp:61` "[state = margin_, parse](auto snapshot) { state->store(parse(snapshot), std::memory_order_relaxed); }" — `subject:af6fb72d7cd9 rule:ed0acfa3f233`
- [x] SA-CONTEXT-002 — ok — `orderservice/internal/functions/order/soft_deadline.hpp:75` "return userver::utils::Async(" / `orderservice/internal/functions/order/soft_deadline.hpp:76` "\"maker-MakeSoftDeadline\", [context = std::move(context), config, &environment]() mutable {" — `subject:af6fb72d7cd9 rule:4ae6812ec23a`
