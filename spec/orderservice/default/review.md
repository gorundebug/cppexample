# Review: review

- [x] SA-GRAPH-002 — `orderService/default` — finding — `graph/example.generated.yaml:1553` "processOrderItemError:" / `graph/example.generated.yaml:1555` "source: processOrderItem" — "The Process Order Item error continuation is placed by itself in the default pipeline; it belongs to the order handler's complete pipeline." — `subject:d53a9a3187fb rule:2e78dd3a737a`
- [x] SA-GRAPH-003 — `orderService/default` — finding — `graph/example.generated.yaml:1553` "processOrderItemError:" / `graph/example.generated.yaml:1555` "source: processOrderItem" / `graph/example.generated.yaml:1556` "type: Error" — "The default pipeline consists of an error continuation of the order pipeline and has no independently named entry or trigger." — `subject:1d5c2a141885 rule:55bcd0f950d8`
