# Pipeline: fanOutWorkflowJob

```mermaid
flowchart LR
  s44[\"Call Fan-Out Activity A
AutomationJob"/]
  s45[\"Call Fan-Out Activity B
AutomationJob"/]
  s46[\"Call Fan-Out Activity C
AutomationJob"/]
  s47(["Consume Fan-Out Workflow Job
AutomationJob"])
  s48["Observe Fan-Out Activity B
AutomationJob"]
  s49["Observe Fan-Out Activity C
AutomationJob"]
  s50["Split Activity A Result"]
  s47 --> s44
  s50 --> s45
  s50 --> s46
  s45 --> s48
  s46 --> s49
  s44 --> s50
```
