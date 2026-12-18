# Pipeline: workflowJob

```mermaid
flowchart LR
  s68[\"Call Sequential Activity A
AutomationJob"/]
  s69[\"Call Sequential Activity B
AutomationJob"/]
  s70(["Consume Workflow Job
AutomationJob"])
  s71["Process Workflow Job
AutomationJob"]
  s72["Workflow Pause"]
  s72 --> s68
  s68 --> s69
  s71 --> s70
  s69 --> s71
  s70 --> s72
```
