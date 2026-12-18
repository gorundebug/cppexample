# Pipeline: scheduledActivity

```mermaid
flowchart LR
  s51["Process Scheduled Activity
AutomationJob"]
  s52["Scheduled Activity Pause"]
  s53(["Temporal Activity Schedule
AutomationJob"])
  s52 --> s51
  s53 --> s52
  s51 --> s53
```
