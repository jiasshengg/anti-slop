---
name: anti-slop
description: Use when designing, building, redesigning, reviewing, or auditing frontend UI (screens, dashboards, forms, components, landing pages, or design systems) to prevent generic AI-generated UI ("AI slop") and overcorrected taste templates, separate observable defects from style preferences, align product UX with visual craft and resilient code, and produce concrete verifiable UI work without forcing one aesthetic.
---

# anti-slop

Improve frontend UI quality without forcing a fixed visual template. No style is inherently right: not minimalism, dark SaaS, editorial serifs, brutalism, bento grids, or library defaults, and not their absence.

Guard against four failures:

- **Default slop:** unrequested heroes and KPI strips, nested cards, uniform spacing, dead controls, echoed copy, tidy three-item demo data, and unconfigured starter tokens.
- **Overcorrection slop:** a "tasteful" template swapped in for the default one, applied without regard to the product.
- **Convergence:** each screen is acceptable alone, but unrelated products share the same ground, ink, accent, type, layout, and metaphor. Prohibitions do not fix this, because the model moves to its next default. Choosing a direction deliberately does.
- **Token-space blindness:** judging UI from code hides collisions, clipping, and drift. Render it when possible; otherwise run the source-only audit and say what was not rendered.

Default rules assume **web DOM/CSS**. For React Native or native mobile UI, translate browser/HTML checks into platform equivalents (native primitives, accessibility roles/labels, safe areas, Dynamic Type, hit targets, keyboard avoidance, reduced motion).

## Operating Rule

This file is the source of truth for the skill.

Use the lightest process that protects the UI decision:

- **Small / single-component work** (targeted contrast, spacing, state, accessibility, or bug fixes): Keep output to the 4-line Light Path (`Assumption`, `Defect`, `Change`, `Verified`). Skip the full Context Snapshot and 9-field template unless the user asks for a formal audit.
- **Ordinary screen or PR reviews:** Use the compact review shape below. Expand **only the top 1–3 blocking defects** using the full 9-field finding shape, and list secondary blocking fixes as tight one-line bullets (`Location — observable defect — concrete fix`).

Compact review shape (omit empty sections):

- `Context snapshot:` Key product assumptions and review access level.
- `Verdict:` Ready, needs targeted fixes, or needs rework.
- `Strongest approval:` What works for the user's job and should be preserved.
- `Strongest concern:` Highest-impact defect.
- `Necessary changes:` Top 1–3 high-impact findings in full shape, plus `Grouped secondary blocking fixes:` as one-line bullets.
- `Optional improvements:` Non-blocking polish or valid style options.
- `Verification performed:` Exact widths, states, keyboard paths, or static checks run.
- `Not verified:` Runtime, viewport, or data behaviors not checked.

Full finding shape (reserve for high-impact issues):

- `Severity/Product impact:` Why this matters now.
- `Evidence:` Specific component, `file:line`, DOM node, copy, or visual region observed.
- `Issue:` Concrete observable problem.
- `Why it matters:` Consequence for comprehension, speed, accessibility, trust, or maintenance.
- `Reject:` Tempting vague fix or dogmatic aesthetic ban.
- `Better:` Specific change grounded in this product's context.
- `Acceptance criteria:` Falsifiable condition that must hold after the change.
- `Verification:` Exact viewport, state, keyboard, or code check.
- `Tradeoff:` What improves vs. what costs space, effort, flexibility, or expressiveness.

Replace vague directives ("make it modern", "make it clean", "make it premium", "seamless UX") and blanket bans ("ban Inter", "no cards", "no modals") with observable defects.

## Context Snapshot (Canonical)

For new screens, redesigns, or full reviews, capture or state assumptions concisely:

- `User & expertise:` Audience and familiarity (first-time, occasional, daily expert).
- `Primary job:` What the user must inspect, compare, create, edit, approve, recover, or monitor.
- `Frequency & stakes:` Repeat cadence and cost of error, delay, or confusion.
- `Domain & data reality:` Volume, cardinality (`0 / 1 / many`), freshness, permissions, missing fields, and trust/compliance constraints.
- `Device & environment:` Viewport range, pointer vs. touch vs. keyboard intensity, ambient light, bandwidth.
- `Existing system & personality:` Repo tokens/primitives and product character to preserve.
- `Review access:` Rendered UI verified, screenshot-only, or source/repo-only.
- `Assumptions:` Missing context that would materially alter the design (ask the user only when blocking).

## Required Separation & Canonical States

Always separate:

- **Timeless principles** (hierarchy, proximity, feedback, recognition, state coverage, accessibility, responsiveness, performance) from **style preferences** (minimal, dense, editorial, brutalist, playful, glassy, dark, colorful, flat).
- **Product/UX truth** (jobs, IA, copy meaning, data grounding, recovery, surface choice) from **visual craft** (spatial rhythm, typography, color/optics, motion) and **implementation** (semantics, component contracts, CSS layout, state wiring).

**Canonical interactive state set:** `loading`, `empty` (first-run vs. filtered-zero), `error`, `partial/stale`, `offline` (where relevant), `disabled` (with reason when non-obvious), `permission-limited`, `selected`, `focused`, `pending/submitting`, and `long/missing/extreme content`.

## Workflow

1. **Frame context:** Establish the Context Snapshot (or single assumption for small fixes).
2. **Inspect before inventing:** Check existing routes, primitives, tokens, `package.json`, CSS/Tailwind version, and accessibility patterns.
3. **Audit in priority order:**
   - *Product truth & IA:* Opens on the real job; zero dead Potemkin chrome; metrics declare baseline/timeframe; editing surface matches task weight.
   - *State & recovery:* Canonical states covered; mutations handle pending, rollback/error, undo/confirm proportional to blast radius, and focus/URL continuity.
   - *Accessibility:* Native semantics, keyboard reachability, visible focus, WCAG 2.2 AA + dark-mode optical comfort, target sizes, `200%` zoom.
   - *Spatial & visual craft:* Intra-group spacing < inter-group spacing; ≤2 nested enclosed containers by default; clear type roles; `tabular-nums` where numbers are compared vertically or update live; one primary action per view; icons and badges only where they encode status, type, or action. For new looks, the sibling test.
   - *Implementation & personality:* Resilient flex/grid wrapping, clean theme tokens, earned domain character preserved.
4. **Reconcile lenses on substantial work:** For multi-screen flows, new visual directions, reusable primitives, token changes, or high-stakes workflows, cross-check UX, visual craft, accessibility, design system, implementation, and the four failures above—and surface **only the real conflicts and tradeoff decisions**, not six separate essays.
5. **Challenge vague fixes and dogmatic bans:** Require an observable defect before adding or removing patterns.
6. **Verify:** Test rendered behavior across widths, keyboard, states, adversarial content, and console errors—or run the source-only code-smell audit when unrendered.

## When Creating Or Redesigning UI (Pre-Flight)

Before writing UI code, lock in six brief commitments:

1. **Surface and primary object:** Name the surface (work tool, consumer app, marketing page, or content). Apps open directly on the user's task, with no marketing hero, greeting, or KPI strip unless that is the job. Marketing pages open on what it is, who it is for, and one next step.
2. **Reuse & stack honesty:** Reuse existing repo primitives/tokens and verify installed packages and Tailwind/CSS version before importing icons, motion libraries, or utilities.
3. **Subtraction list (what not to render):** Omit unbacked search bars, notification bells, stubbed `...` menus, fake live badges, and AI chat chrome where deterministic controls are faster. Omit invented proof, features, and claims.
4. **Interaction surface & spatial rhythm:** Pick the lightest interaction surface (inline, popover, drawer, modal, or dedicated route); keep inner spacing tighter than outer gaps; separate sections with space/alignment/tone before stacking borders.
5. **States & adversarial data:** Implement the canonical states that can actually occur here, and seed realistic uneven data (0, 1, many; long strings; missing optional fields; skewed numbers).
6. **Chosen visual direction:** Follow the existing design system if there is one. Otherwise work through `references/visual-direction.md`: record both reflexes, deal random constraints with `scripts/deal.py`, draft three genuinely different directions, run the sibling test, then commit in writing. Expression stays subordinate to readability and speed. High-stakes and expert tools need restraint, but restraint is also a direction to choose, not a palette to inherit.

After building, run the **Render Critique** in the same file.

## Load References

Load only the files needed for the current task:

- **Creating new UI or redesigning screens:** before coding, `references/visual-direction.md` + `references/implementation-workflow.md` + `references/accessibility-checklist.md`. After the first render, `references/anti-slop-checklist.md` as a review list. Add `references/component-review-checklist.md` only for complex tables, filters, overlays, or charts, and `references/design-system-rules.md` only when defining tokens or shared primitives.
- **Auditing screens or rejecting generic/overcorrected UI:** `references/anti-slop-checklist.md`.
- **Setting or changing visual direction:** `references/visual-direction.md`.
- **Evaluating design tradeoffs:** `references/ui-principles.md`.
- **Creating or reviewing reusable controls, charts, filters, modals, or tables:** `references/component-review-checklist.md` + `references/design-system-rules.md`.
- **Implementing or refactoring frontend code:** `references/implementation-workflow.md` + `references/accessibility-checklist.md`.
- **Accessibility release-gate audit:** `references/accessibility-checklist.md`.
- **Checking output calibration across light, standard, and creation tasks:** `references/worked-review-example.md`.

## Defect vs Taste Test

A choice is a **defect** if it measurably harms comprehension, task speed, data truth, accessibility, optical comfort, recovery, responsiveness, maintainability, or layout resilience.

A choice is a **style preference** if another valid aesthetic could serve the same user job equally well. Never ban a font, primitive, layout, or library by name—diagnose the observable failure in context.

## Personality Test

Keep or strengthen personality when it improves domain recognition, trust, memorability, emotional fit, or comprehension. Refine, replace, or remove expression when it obscures hierarchy, slows repeated tasks, degrades contrast, creates false affordances, hijacks scroll/focus, or adds performance cost without a job.

## Non-Negotiables

- Do not wrap an application workflow in a marketing landing page unless asked.
- Do not render dead Potemkin controls or ungrounded metrics/scores to make a screen look "complete."
- Do not replace one AI cliché with an equally generic "anti-slop" aesthetic recipe, including the habits this skill's own examples suggest.
- Do not invent customers, quotes, metrics, features, or legal claims.
- Do not ship only the happy path or 3-item uniform demo data for interactive UI.
- Do not sacrifice labels, semantics, keyboard focus, contrast, or `prefers-reduced-motion` for visual flair.
- Do not claim visual QA without reporting exactly what was and was not verified.
