# Comparison With Other Skills

Use this reference when benchmarking `anti-slop` against other frontend, design, or UI agent skills. Do not copy other skills directly. Use comparison to sharpen what `anti-slop` should do, what it should avoid, and where it should stay intentionally different.

## Skills Compared

- Anthropic `frontend-design` skill: official public skill focused on distinctive frontend visual direction.
- Anthropic Agent Skills documentation: official skill structure and progressive disclosure guidance.
- Local `frontend-app-builder`: image-led concepting, implementation fidelity, browser verification, and mismatch review.
- Local `frontend-testing-debugging`: rendered frontend debugging and verification discipline.
- Local `shadcn` skill: component-library routing and reuse.
- Local `react-best-practices`: prioritized React/Next.js performance guidance.
- Local taste/redesign skills including `design-taste-frontend`, `redesign-existing-projects`, `high-end-visual-design`, `minimalist-ui`, and `image-to-code`.

External sources:

- Anthropic `frontend-design`: https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md
- Anthropic Agent Skills overview: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview

## What Other Skills Do Well

- **Anthropic `frontend-design`:** Strong at subject-grounded creative direction. It asks the agent to derive visual choices from the brief, plan palette/type/layout/signature before coding, and critique whether the plan feels generic.
- **Official skill docs:** Reinforce a compact `SKILL.md`, trigger-focused description, and progressive disclosure through references loaded only when needed.
- **Frontend app builders:** Strong at source-of-truth discipline: concept or spec first, implementation second, then screenshot/fidelity verification.
- **Frontend testing skills:** Strong at requiring rendered proof, screenshots, browser checks, console inspection, viewport checks, and explicit residual risk.
- **Component-library skills:** Strong at inspecting project context and using existing primitives before inventing new components.
- **React/performance skills:** Strong at priority categories and concrete implementation rules.
- **Taste/redesign skills:** Strong at naming common AI-generated UI tells such as fake data, missing states, generic copy, fragile layout, and default visual tropes.

## What They Miss

- Many design/taste skills overfit one aesthetic by banning specific fonts, palettes, layouts, card patterns, icon sets, or motion styles.
- Some skills confuse "premium" with a fixed recipe instead of product fit.
- Some implementation-heavy skills are strong on code correctness but weaker on product truth, information architecture, and whether the UI answers a real user question.
- Some creative skills are best for expressive websites and first-pass visual direction, but less suited to dense tools, regulated workflows, admin surfaces, or design-system review.
- Some skills mandate image generation, motion, or distinctive visual risk even when the task calls for predictability and operational clarity.

## What Anti-Slop Should Borrow

- Borrow Anthropic's idea that distinctive UI should come from the subject matter, audience, and job-to-be-done, not from banning common styles.
- Borrow progressive disclosure: keep `SKILL.md` concise and load focused references only when needed.
- Borrow proof discipline from testing and app-builder skills: report what was rendered, checked, and not verified.
- Borrow component-library discipline: inspect the repo's existing primitives, tokens, and accessibility patterns before proposing new UI.
- Borrow priority thinking from implementation skills: distinguish blocking defects from optional style improvements.

## What Anti-Slop Should Avoid

- Do not copy fixed aesthetic bans such as "no cards", "no gradients", "no centered layouts", "no Inter", or "always use motion".
- Do not require image-first concepting for every task.
- Do not require a bold aesthetic risk for high-stakes, regulated, expert, or operational UI.
- Do not turn every review into a long rules audit. Group minor findings and reserve the full finding format for high-impact issues.
- Do not become a general frontend design generator. The skill's purpose is critique, justification, differentiation from generic AI UI, and practical review.

## Differentiation

`anti-slop` is different from a normal frontend design skill because it is a review discipline before it is a design direction. It focuses on:

- Detecting generic AI-looking UI.
- Forcing critique before redesign.
- Separating taste from defects.
- Making agents justify design decisions with evidence, tradeoffs, and verification.
- Preserving product personality when it has a job.
- Avoiding both overdecorated generic output and over-minimal generic output.

## Resulting Guidance

Keep `anti-slop` concise. Add comparison findings only when they improve usability:

- Use a context snapshot and review access level before critique.
- For new UI, optionally define subject, audience, single job, palette/token direction, type roles, layout concept, and one product-specific signature element.
- Keep that creative direction subordinate to product context, accessibility, existing design-system constraints, and the defect-vs-taste test.
- Keep `/anti-slop` documented as an optional adapter, not the skill itself.
