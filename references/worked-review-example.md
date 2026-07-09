# Worked Review Example

Use this when the requested output shape is unclear. Keep real reviews shorter or longer based on impact.

```text
Context snapshot:
User: Operations manager reviewing delayed shipments.
Primary task: Identify which orders need intervention today.
Frequency: Repeated daily workflow.
Stakes: Late action can miss customer commitments.
Review access: Screenshot-only.
Unknowns/assumptions: No live keyboard or data-state verification.

Verdict:
Needs targeted fixes before shipping.

Strongest approval:
The table keeps shipment ID, destination, owner, and status in one scannable row, which fits the user's monitoring task.

Strongest concern:
The alert banner, export button, and row-level escalation actions all use the same filled red treatment, so urgency and action hierarchy collapse into one visual signal.

Necessary changes:
Severity/Product impact: High.
Evidence: The page uses red fill for the delay banner, export action, and every escalation button.
Issue: Status severity and action priority are indistinguishable.
Why it matters: Users may miss the one order that needs action now or treat routine export as an urgent path.
Reject: "Make it cleaner" or "remove red."
Better: Reserve red fill for destructive or urgent escalation, use neutral styling for export, and show delayed status with a badge plus timestamp.
Acceptance criteria: One urgent row action is visually dominant; export is secondary; delayed status remains visible without competing with actions.
Verification: Check desktop and mobile table layouts, keyboard focus order, color contrast, and at least one long destination name.
Tradeoff: Less dramatic page styling, stronger operational priority.

Optional improvements:
Add data freshness near the table title if delays depend on live feeds.

Verification performed:
Screenshot structure reviewed.

Not verified:
Rendered breakpoints, keyboard behavior, contrast ratios, loading/error/empty states, and console errors.
```
