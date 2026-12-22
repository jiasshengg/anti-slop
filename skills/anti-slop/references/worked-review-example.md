# Worked Examples (Calibrated Output Shapes)

These examples show output shape and level of detail. Their products are operational tools; do not copy their visual choices into other work.

Use these three compact models to match ceremony to task size (`SKILL.md` Operating Rule). Never expand trivial issues into 9-field blocks.

## 1. Small / Single-Component Fix (Light Path)

Use for targeted component, contrast, spacing, or state fixes—skip the full Context Snapshot:

```text
Assumption: Repeat-use billing table row action; must work across pointer, touch, and keyboard.
Defect (not taste): The "Refund" action is a hover-only `<div onClick>` in muted gray (`#94a3b8` on `#ffffff`, 2.56:1) with no pending guard—unreachable by keyboard/touch, below WCAG AA, and vulnerable to double-refund clicks.
Change: Replace with `<button type="button">`, keep visible (or persistently focusable/reachable via row actions), raise text contrast to `#475569` on `#ffffff` (7.58:1), lock pending state during mutation, and open a confirmation naming exact refund amount + customer.
Verified: Source JSX semantics, contrast math (7.58:1), and pending lock logic. Not verified: live browser keyboard traversal.
```

## 2. Ordinary Screen Review (Compact Shape + Grouped Minor Findings)

Use full 9-field structure **only for the top 1–3 blocking defects**; group secondary fixes as one-line bullets:

```text
Context snapshot:
User & expertise: Daily operations manager triaging delayed shipments.
Primary job: Spot orders needing escalation today and intervene without losing filter context.
Frequency & stakes: 20+ sessions/day; missed delays breach customer SLAs.
Domain & data reality: 0–800 delayed rows, long international addresses, live carrier feeds.
Device & environment: 1280×720 warehouse laptop + occasional mobile check.
Existing system & personality: Utilitarian dark/light logistics console using shared table/badge primitives.
Review access: Source + screenshot (no live server run).
Assumptions: Export is routine reporting, not an emergency flow.

Verdict:
Needs targeted fixes before shipping.

Strongest approval:
The table keeps shipment ID, carrier, SLA countdown, owner, and status in one scannable row without forcing users to click into detail modals.

Strongest concern:
Red visual saturation and ungrounded KPI chrome collapse severity hierarchy while pushing actionable rows below the 1280×720 laptop fold.

Necessary changes:
Severity/Product impact: High (task speed and alert recognition).
Evidence: Top banner, 4 hardcoded KPI cards (`+14.2%` with no baseline), routine "Export CSV" CTA, and every row's "Escalate" button use filled red or tall card wrappers consuming ~460px of vertical height.
Issue: Primary alert severity, decorative summary chrome, and routine actions share identical visual priority and starve above-the-fold table space.
Why it matters: Operators scroll past ungrounded summary tiles on every load and cannot separate routine export or minor 1h delays from SLA-breaching shipments.
Reject: "Make the dashboard cleaner" or "switch to an editorial minimalist theme."
Better: Collapse the 4 tall KPI cards into a compact clickable filter strip with real counts and baseline (`14 breaching <2h · +3 vs. yesterday`), demote "Export CSV" to a neutral secondary `<button type="button">`, and reserve filled red strictly for SLA-breach escalation.
Acceptance criteria: At 1280×720, >= 6 shipment rows render above the fold; only breaching row actions carry high-chroma red fill; every variance count declares its baseline window.
Verification: Render at 1280×720 and 375px; test squint/grayscale hierarchy and 0 / 1 / 500-row datasets.
Tradeoff: Less dramatic summary chrome on first impression, substantially faster daily triage.

Grouped secondary blocking fixes:
- `ShipmentRow.tsx:48` — `tabular-nums` missing on SLA countdown and order value columns causing horizontal digit jitter — apply `tabular-nums` and right-align currency.
- `ShipmentRow.tsx:62` — destination flex cell lacks `min-w-0`, causing 70-char addresses to overflow horizontally at 768px — add `min-w-0` and 2-line clamp with full address in drawer/tooltip.
- `FilterBar.tsx:19` — active status filter lives only in `useState` and resets on Refresh/Back — sync `?status=&sort=&page=` to URL search params.

Optional improvements:
Show carrier feed timestamp (`Updated 40s ago`) beside the filter strip so operators trust stale vs. live status.

Verification performed:
Screenshot hierarchy/fold measurement and static JSX/Tailwind audit of `ShipmentTable`, `ShipmentRow`, and `FilterBar`.

Not verified:
Live keyboard focus restoration on drawer close, screen-reader live announcements, and network error rollback.
```

## 3. Creating New UI (Pre-Flight Commitment Snapshot)

Emit or lock in internally before writing a new screen from scratch:

```text
Pre-flight plan (API Key Management View):
1. Surface and primary object: Work tool. Opens directly on active API keys table + "Create key" primary CTA (no hero banner or 4-card KPI strip).
2. Reuse & stack: Reuse existing `Table`, `Dialog`, `Badge`, and semantic tokens; no new npm packages.
3. Subtraction list: Omit unbacked global search, notification bell, and decorative sparklines.
4. Interaction surface & spatial rhythm: Inline scope/last-used scanning in table; modal dialog ONLY for one-time secret reveal and typed-name revocation confirm; single flat table surface (no card-in-card wrapper).
5. States & adversarial data: Handle loading skeleton, load/revoke error recovery, permission-limited read-only viewer, 0 keys (empty state + docs link + Create CTA), 1 key, 80 keys, long descriptions (`min-w-0`), middle-truncated monospace key ID (`sk_live_...9f2a`) with copy button, and pessimistic revoke lock.
6. Chosen visual direction: Existing design system, so no new direction needed. High-stakes security admin view—reuse existing neutral system tokens and monospace credential styling; skip decorative aesthetic risk.
```
