# Review: SoftDeadline

| Field | Value |
|-------|-------|
| Task | `task-order.SoftDeadline.md` |
| Subject | `orderservice/internal/functions/order/soft_deadline.hpp` |
| Identity | `orderservice/cppUserver/order/SoftDeadline/operator` |

- [x] SA-MAKER-003 — ok — `orderservice/internal/functions/order/soft_deadline.hpp:98` "struct SoftDeadlineDependencies {};" / `orderservice/internal/functions/order/soft_deadline.hpp:115` "return result;" / `orderservice/internal/functions/order/soft_deadline.hpp:101` "MakeSoftDeadline(" — `subject:8528078f8f11 rule:fa40bcf4242b`
- [x] SA-MAKER-005 — ok — `orderservice/internal/functions/order/soft_deadline.hpp:101` "MakeSoftDeadline(" / `orderservice/internal/app/makers.generated.cpp:148` "MakeSoftDeadline(" — `subject:8528078f8f11 rule:dbc8eaff63e2`
- [x] SA-CONFIG-002 — ok — `orderservice/internal/functions/order/soft_deadline.hpp:80` "(void)parse(snapshot);" / `orderservice/internal/functions/order/soft_deadline.hpp:87` "state->store(parse(snapshot)" — `subject:6400c2bc8bef rule:ed0acfa3f233`
- [x] SA-ERROR-002 — ok — `orderservice/internal/functions/order/soft_deadline.hpp:62` "LogError(*logger_, \"soft deadline failed\", error);" / `orderservice/internal/functions/order/soft_deadline.hpp:83` "return error.what();" — `subject:6400c2bc8bef rule:c3948681de40`
- [x] SA-TASK-006 — ok — `orderservice/internal/functions/order/soft_deadline.hpp:50` "if (!deadline) {" / `orderservice/internal/functions/order/soft_deadline.hpp:55` "return std::max(remaining, std::chrono::steady_clock::duration::zero());" — "Nothing described is missing: the delay ends the configured duration before the deadline, is that duration without a deadline and is never negative. Not mentioned: a failed delay is logged and the order is dropped." — `subject:fc611bea4bb3 rule:c2d8f85e0cd8`
- [x] SA-TEST-001 — ok — `orderservice/internal/functions/order/soft_deadline_test.cpp:50` "EXPECT_LE(delay, 400ms);" — "soft_deadline_test.cpp: updated, current; checks the margin before a deadline, no deadline, an expired deadline, a failed delay and configuration reload." — `subject:aaab35f2de9a rule:0216d2d38799`
