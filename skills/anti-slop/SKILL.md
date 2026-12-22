---
name: anti-slop
description: Use when designing, building, redesigning, reviewing, or auditing frontend UI (screens, dashboards, forms, components, landing pages, or design systems) to prevent generic AI-generated UI ("AI slop") and overcorrected taste templates, separate observable defects from style preferences, align product UX with visual craft and resilient code, and produce concrete verifiable UI work without forcing one aesthetic.
---

# anti-slop

Improve frontend UI quality without forcing a fixed visual template. Do not assume minimalism, Apple-style clean, dark SaaS, editorial serifs, brutalism, bento grids, shadcn defaults, gradients, no gradients, cards, or no cards is inherently right.

Guard against **two orders of AI UI slop** and **token-space visual blindness**:

- **First-order default slop (statistical median):** Unrequested KPI strips and hero wrappers inside utility apps, nested card-in-card borders, uniform `p-6 gap-6` spacing, inert Potemkin controls, tautological copy, 3-item happy-path mock data, purple/glow/`✨` clichés, and unconfigured starter tokens.
- **Second-order overcorrection slop (dogmatic "taste" templates):** Swapping one monoculture for another—forcing editorial serifs and gallery whitespace onto dense tools, warm-cream/terracotta clichés, fake `SYS // 01` terminal cosplay, double-bezel bento boxes on linear workflows, scroll-jacking or perpetual motion loops, and low-contrast "luxury" gray or grain overlays that fail readability.
- **Token-space blindness:** Generating or reviewing code without rendered inspection hides spatial collisions, clipping, halation, broken sticky/overflow rules, and alignment drift. Verify rendered UI whenever possible; when restricted to source code, run an explicit static code-smell audit and state what was not rendered.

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
   - *Spatial & visual craft:* Intra-group spacing < inter-group spacing; ≤2 nested enclosed containers by default; clear type roles + `tabular-nums` on comparative numbers; focal CTA emphasis; intentional badge and icon density.
   - *Implementation & personality:* Resilient flex/grid wrapping, clean theme tokens, earned domain character preserved.
4. **Reconcile lenses on substantial work:** For multi-screen flows, new visual directions, reusable primitives, token changes, or high-stakes workflows, cross-check UX, visual craft, accessibility, design system, implementation, and first/second-order slop—and surface **only the real conflicts and tradeoff decisions**, not six separate essays.
5. **Challenge vague fixes and dogmatic bans:** Require an observable defect before adding or removing patterns.
6. **Verify:** Test rendered behavior across widths, keyboard, states, adversarial content, and console errors—or run the source-only code-smell audit when unrendered.

## When Creating Or Redesigning UI (Pre-Flight)

Before writing UI code, lock in six brief commitments:

1. **Primary object & first screen:** Start directly on the user's task (no marketing hero, cheerleading greeting, or 4-KPI strip unless the job is marketing or executive summary).
2. **Reuse & stack honesty:** Reuse existing repo primitives/tokens and verify installed packages and Tailwind/CSS version before importing icons, motion libraries, or utilities.
3. **Subtraction list (what not to render):** Omit unbacked search bars, notification bells, stubbed `...` menus, fake live badges, and `AI ✨` chat chrome where deterministic controls are faster.
4. **Surface & spatial rhythm:** Pick the lightest interaction surface (inline, popover, drawer, modal, or dedicated route); enforce tighter inner spacing than outer gaps; separate sections with space/alignment/tone before stacking borders.
5. **States & adversarial data:** Implement the canonical states for interactive views and test/seed realistic uneven data (0, 1, many; long unbroken strings; missing optional fields; skewed numbers) instead of 3 neat mock items.
6. **Earned visual direction (when inventing a look):** Define palette/surface tokens, 3–4 per-component type roles, layout structure, and a cohesive product-grounded signature direction (typically one focal detail on utility tools)—subordinate to readability, speed, and existing brand rules. Skip aesthetic risk on high-stakes or expert operational tools.

## Load References

Load only the files needed for the current task:

- **Creating new UI or redesigning screens:** `references/implementation-workflow.md` + `references/anti-slop-checklist.md` + `references/accessibility-checklist.md` (add `references/design-system-rules.md` if touching tokens or shared primitives).
- **Auditing screens or rejecting generic/overcorrected UI:** `references/anti-slop-checklist.md`.
- **Setting visual direction or evaluating design tradeoffs:** `references/ui-principles.md`.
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
- Do not replace one AI cliché with an equally generic "anti-slop" aesthetic recipe.
- Do not ship only the happy path or 3-item uniform demo data for interactive UI.
- Do not sacrifice labels, semantics, keyboard focus, contrast, or `prefers-reduced-motion` for visual flair.
- Do not claim visual QA without reporting exactly what was and was not verified.
