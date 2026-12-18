# Pipeline: scheduledWorkflow

```mermaid
flowchart LR
  s54["Process Scheduled Workflow
AutomationJob"]
  s55["Scheduled Workflow Pause"]
  s56(["Temporal Workflow Schedule
AutomationJob"])
  s55 --> s54
  s56 --> s55
  s54 --> s56
```
