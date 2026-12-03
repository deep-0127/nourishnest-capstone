# AI Use-Case Approval Workflow
```
Idea (any employee) → Intake form (purpose, data used, users, owner)
   → Triage by AI & Risk Officer (data class + risk tier, ≤ 5 working days)
       Tier 1 (Green data, internal only)  → Function head approves → register entry
       Tier 2 (Amber data or customer-facing) → AI Review Group (Risk, CFO, function head, DPO) → pilot with 
            test plan, human owner, kill-switch → 30-day review → scale or stop
       Tier 3 (Red data, hiring, health-adjacent, pricing/penalties) → AI Review Group + CEO + legal opinion
            → DPIA completed → limited pilot with human decision-makers → quarterly audit
   → Post-launch: monthly KPI + incident check; any High residual risk returns to Review Group
```
| Tier | Examples | Approver | Required evidence |
|---|---|---|---|
| 1 | Menu copy drafts, internal summaries | Function head | Register entry |
| 2 | WhatsApp support agent, personalised campaigns | AI Review Group | Test results, escalation rules, owner |
| 3 | Resume screening, anything touching diet/health data | Review Group + CEO | DPIA, bias audit, legal view |

**Kill-switch:** the function head or AI & Risk Officer can pause any AI system immediately; restart needs Review Group sign-off.
