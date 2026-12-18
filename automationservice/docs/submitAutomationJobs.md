# Pipeline: submitAutomationJobs

```mermaid
flowchart LR
  s61(["Local Schedule
AutomationJob"])
  s62["Observe Activity Result
AutomationJob"]
  s63["Observe Workflow Result
AutomationJob"]
  s64["Split On-Demand Jobs"]
  s65[\"Submit Activity Job
AutomationJob"/]
  s66[\"Submit Fan-Out Workflow Job
AutomationJob"/]
  s67[\"Submit Workflow Job
AutomationJob"/]
  s65 --> s62
  s67 --> s63
  s61 --> s64
  s64 --> s65
  s64 --> s66
  s64 --> s67
```
