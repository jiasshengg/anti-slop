---
name: anti-slop
description: Use when designing, reviewing, or implementing frontend UI and you need to avoid generic AI-generated UI, separate timeless principles from style preferences, distinguish product UX from visual styling and implementation concerns, critique tradeoffs, and produce concrete actionable UI guidance without forcing one aesthetic.
---

# anti-slop

Use this skill to improve frontend UI quality without turning the work into a fixed visual template. Do not assume minimalism, Apple-style design, dark SaaS dashboards, shadcn defaults, gradients, no gradients, cards, no cards, or any other single aesthetic is inherently correct.

## Operating Rule

This file is the source of truth for the skill. Adapter docs and README examples should defer to this file rather than redefining the workflow.

Use the lightest process that still protects the UI decision:

- For single-component fixes, small contrast/spacing/state changes, or targeted code review, skip the full context inventory. State only the relevant assumption, run the defect-vs-taste test, and report what was verified.
- For ordinary screen reviews, use the compact final shape below.
- For high-impact findings, broad redesigns, reusable controls, design-system changes, or changes that affect task completion, accessibility, trust, or data correctness, use the full finding shape.

For high-impact design critiques or implementation recommendations, use this shape:

- `Severity/Product impact:` Why this deserves attention now.
- `Evidence:` What was observed in the UI, code, screenshot, or prompt.
- `Issue:` Concrete observable problem.
- `Why it matters:` User, accessibility, product, or implementation consequence.
- `Reject:` Tempting vague or generic fix.
- `Better:` Specific change that fits this product.
- `Acceptance criteria:` What must be true after the change.
- `Verification:` How to check it.
- `Tradeoff:` What improves and what may cost more, become less expressive, or reduce flexibility.

Group minor findings instead of forcing this full format everywhere. Avoid vague advice unless translated into reviewable criteria. Replace "make it beautiful", "make it modern", "make it clean", "make it premium", and "create seamless UX" with concrete observations.

For ordinary UI reviews, use this compact final shape:

- `Context snapshot:` The assumptions that shaped the review.
- `Verdict:` Whether the UI is ready, needs targeted fixes, or needs rework.
- `Strongest approval:` What is working and should be preserved.
- `Strongest concern:` The highest-impact issue.
- `Necessary changes:` Findings that block quality, accessibility, task completion, or maintainability.
- `Optional improvements:` Lower-impact improvements or style options.
- `Verification performed:` What was actually checked.
- `Not verified:` What was not checked.

## Context Snapshot

Before critique or implementation, capture the minimum product context:

- `User:` Primary audience and expertise level.
- `Primary task:` What the user is trying to inspect, compare, create, edit, approve, recover, or monitor.
- `Frequency:` One-time, occasional, repeated, expert, or operational use.
- `Stakes:` Cost of confusion, delay, error, or inaccessibility.
- `Domain constraints:` Business, safety, trust, compliance, data, or brand constraints.
- `Device/context:` Desktop, mobile, field use, keyboard-heavy, touch-heavy, low bandwidth, etc.
- `Existing personality:` What visual or interaction character should be preserved.
- `Success criteria:` How the UI will be judged.
- `Review access:` Source-only, screenshot-only, repo-only, or rendered UI verified.
- `Unknowns/assumptions:` What is missing.

If context is missing, state assumptions explicitly. Ask only for missing information that would materially change the UI decision.

## Required Separation

Always separate:

- **Timeless UI principles:** hierarchy, proximity, consistency, feedback, state coverage, accessibility, performance, responsive behavior.
- **Style preferences:** minimal, playful, dense, editorial, brutalist, glassy, flat, skeuomorphic, dark, colorful, restrained.
- **Product/UX concerns:** user jobs, information architecture, workflows, states, recovery, trust, decision context.
- **Visual styling concerns:** typography, spacing, color, composition, imagery, motion, brand expression.
- **Implementation concerns:** semantic HTML, component contracts, responsive CSS, data rendering, performance, verification.

## Workflow

1. Create a context snapshot.
2. Inspect existing product flows, routes, components, tokens, styles, accessibility patterns, and rendered behavior before inventing new patterns.
3. Evaluate the UI in this order: task clarity, information architecture, state coverage, accessibility, visual hierarchy, design-system fit, implementation resilience, personality.
4. For substantial work, run separate critique passes from product UX, visual design, accessibility, design-system, implementation, and skeptical anti-slop perspectives. Substantial work means multi-screen flows, new visual directions, reusable primitives, design-system/token changes, or UI where mistakes could materially affect conversion, accessibility, trust, safety, money, or operational decisions. Reconcile disagreements before editing.
5. Challenge generic fixes and generic bans. Ask what observable defect the fix or removal addresses.
6. Preserve visual or interaction choices that improve recognition, trust, domain fit, emotional tone, memorability, or comprehension. Remove decoration only when it weakens comprehension, trust, accessibility, performance, task speed, or implementation resilience.
7. Verify rendered behavior when implementing: multiple widths, keyboard use, focus, loading, empty, error, long content, missing content, and console errors.

## When Creating New UI

If the task requires inventing a new visual direction, create a brief design direction before coding:

- Subject, audience, and single job.
- Palette/token direction, type roles, layout concept, and one memorable product-specific signature element.
- Why those choices fit the product context.

Keep this optional and subordinate to product context, accessibility, existing design-system constraints, and the defect-vs-taste test. Do not require aesthetic risk for high-stakes, regulated, or expert operational UI.

## Load References

Load only the references needed for the task:

- `references/ui-principles.md`: when setting design direction or reviewing overall UI quality.
- `references/anti-slop-checklist.md`: when auditing AI-generated UI or rejecting vague advice.
- `references/component-review-checklist.md`: when reviewing buttons, forms, cards, tables, nav, dialogs, filters, and repeated UI primitives.
- `references/implementation-workflow.md`: when implementing or refactoring frontend code.
- `references/accessibility-checklist.md`: required with implementation workflow for any interactive UI.
- `references/design-system-rules.md`: when working with tokens, components, variants, themes, density, or brand systems.
- `references/worked-review-example.md`: when the requested output shape is unclear or the agent needs a concrete model for one complete review.

When creating or changing reusable controls, load both `references/component-review-checklist.md` and `references/design-system-rules.md`.

## Defect vs Taste Test

A choice is a defect if it measurably harms comprehension, task speed, accessibility, trust, recovery, responsiveness, maintainability, or implementation resilience.

A choice is a style preference if another valid aesthetic could satisfy the same product need. When unsure, name the observable harm instead of judging the aesthetic.

## Personality Test

Keep or strengthen personality when it improves recognition, trust, domain fit, emotional tone, memorability, or comprehension.

Refine, replace, or remove expression when it hides hierarchy, slows the task, lowers contrast, breaks layout, obscures state, creates fake affordances, or adds performance cost without a job.

## Non-Negotiables

- Do not turn an app request into a landing page unless the user asked for one.
- Do not use decoration to hide weak product thinking.
- Do not ship only the happy path for interactive UI.
- Do not remove labels, focus indicators, contrast, or semantic HTML for aesthetics.
- Do not hardcode repeated dynamic content unless it is truly static.
- Do not make every product look the same in the name of taste.
- Do not reject expressive visuals just because they are expressive; reject them only when they fail the context.
- Do not claim visual QA without reporting what was and was not verified.
