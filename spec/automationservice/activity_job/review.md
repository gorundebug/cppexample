# Review: review

- [x] SA-GRAPH-002 — `automationService/activityJob` — ok — `graph/example.generated.yaml:1052` "activityJob:" / `graph/example.generated.yaml:1063` "type: Delay" / `graph/example.generated.yaml:1062` "source: consumeActivityJob" — `subject:be23c9421628 rule:2e78dd3a737a`
- [x] SA-EFFECT-001 — `automationService/activityJob/consumeActivityJob` — ok — `graph/example.generated.yaml:234` "temporalExecutionType: Activity" / `automationservice/internal/functions/activity/activityjobendpointsource.go:24` "sc.Collect(ctx, value)" — `subject:1ea17f7c5e23 rule:5eaf0123540c`
- [x] SA-MODEL-005 — `automationService/activityJob/consumeActivityJob` — ok — `graph/example.generated.yaml:234` "temporalExecutionType: Activity" / `graph/example.generated.yaml:226` "maximumAttempts: 3" / `graph/example.generated.yaml:233` "taskQueue: automation-activity-jobs" / `graph/example.generated.yaml:219` "activityStartToCloseTimeout: 30000" — `subject:201fb5f672d7 rule:58d502fc37f2`
