# Pipeline: activityJob

```mermaid
flowchart LR
  s35["Activity Pause"]
  s36(["Consume Activity Job
AutomationJob"])
  s37["Process Activity Job
AutomationJob"]
  s36 --> s35
  s37 --> s36
  s35 --> s37
```
