# Review: review

- [x] SA-GRAPH-002 — `automationService/activityJob` — ok — `graph/example.generated.yaml:1053` "activityJob:" / `graph/example.generated.yaml:1064` "type: Delay" / `graph/example.generated.yaml:1063` "source: consumeActivityJob" — `subject:0fa95ad10a1e rule:2e78dd3a737a`
- [x] SA-EFFECT-001 — `automationService/activityJob/consumeActivityJob` — ok — `graph/example.generated.yaml:234` "temporalExecutionType: Activity" / `automationservice/internal/functions/activity/activityjobendpointsource.go:24` "sc.Collect(ctx, value)" — `subject:83933c197ab1 rule:a23fdf0f101d`
- [x] SA-MODEL-005 — `automationService/activityJob/consumeActivityJob` — ok — `graph/example.generated.yaml:234` "temporalExecutionType: Activity" / `graph/example.generated.yaml:226` "maximumAttempts: 3" / `graph/example.generated.yaml:233` "taskQueue: automation-activity-jobs" / `graph/example.generated.yaml:219` "activityStartToCloseTimeout: 30000" — `subject:9a31b97c6a40 rule:58d502fc37f2`
