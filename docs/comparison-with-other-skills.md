# Comparison With Other Skills

Use this reference when benchmarking `anti-slop` against other frontend, design, or UI agent skills. Do not copy aesthetic dogma from other skills. Use comparison to sharpen what `anti-slop` diagnoses, what universal engineering heuristics it translates, and where it stays intentionally different.

## Skills Compared

- Anthropic `frontend-design` skill: public skill focused on distinctive subject-grounded visual direction.
- Official Agent Skills documentation (Anthropic / cross-agent `.agents/skills/` specs): compact `SKILL.md` entry point and progressive disclosure.
- App-builder & verification skills (`frontend-app-builder`, `frontend-testing-debugging`, `image-to-code`): spec-first generation, browser rendering proof, viewport/console checks, and mismatch reporting.
- Component & framework skills (`shadcn`, `react-best-practices`): repo inspection, primitive reuse, and prioritized engineering rules.
- Opinionated "taste" and aesthetic skills (`design-taste-frontend`, `high-end-visual-design`, `redesign-existing-projects`, `gpt-taste`, `minimalist-ui`, `industrial-brutalist-ui`, `stitch-design-taste`).

External sources:

- Anthropic `frontend-design`: https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md
- Anthropic Agent Skills overview: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview

## What Other Skills Do Well

- **Subject-grounded creative planning (`frontend-design`):** Derives palette, type roles, layout, and signature detail from the subject and audience before coding.
- **Progressive disclosure (official skill guides):** Keeps `SKILL.md` lean and loads task-specific references on demand.
- **Rendered proof discipline (testing & builder skills):** Verifies actual viewports, console output, states, and honest residual risk instead of trusting static JSX reading.
- **Optical & CSS craft details (taste/redesign skills):** Surfaces genuinely useful mechanics such as `min-h-dvh`, `tabular-nums`, concentric border-radius math, prose `ch` measure, `text-wrap: balance`, compositor-only motion (`transform`/`opacity`), and single-temperature neutral ramps.

## Empirical Proof That Dogmatic Taste Bans Collapse Into Second-Order Slop

Auditing seven local "anti-generic / high-taste" skills side by side exposes why aesthetic bans cannot serve as universal UI quality rules:

1. **Direct cross-skill contradictions on "mandatory" bans:**
   - *Centered hero layouts:* Strictly banned by `design-taste-frontend` and `stitch-design-taste` above mid-variance; marked *"Highly Preferred"* by `gpt-taste`.
   - *`Inter` typeface:* Banned by six taste skills as "AI slop"; explicitly prescribed (`Inter Extra Bold/Black`) by `industrial-brutalist-ui`.
   - *`Heroicons`:* Prescribed by `redesign-existing-projects`; explicitly banned by `minimalist-ui`.
   - *Overlapping / z-axis rotated cards:* Mandated by `high-end-visual-design` and `redesign-existing-projects`; strictly banned by `stitch-design-taste`.
2. **Internal self-contradictions & performance traps:**
   - Multiple skills ban layout-thrashing animations in one section and prescribe `transition: all` or `800ms` animated `filter: blur()` entrances a few paragraphs later, or prescribe `overflow-x: hidden` on root containers (which breaks `position: sticky`).
   - Several mandate perpetual infinite animation loops on active cards or GSAP `ScrollTrigger` pinning + `opacity: 0.1` scrubbed paragraphs, breaking WCAG 2.2.2 (Pause, Stop, Hide), `prefers-reduced-motion`, and daily scan speed.
3. **"Taste-first" palettes failing WCAG AA contrast:**
   - Literal prescribed hex pairs—such as warm gray `#787774` on bone `#F7F6F3` (**4.14:1**) or hazard red `#E61919` on `#0A0A0A` (**4.26:1**)—fail WCAG 2.2 AA `4.5:1` normal-text legibility before grain or photo overlays are even applied.
4. **Secondary-mode monoculture:**
   - When prompted away from purple-indigo SaaS defaults using rigid taste recipes, LLMs jump straight to an equally recognizable second monoculture: warm cream/terracotta + editorial serif display type with one colored italic word, or fake `[ SYS // 01 ]` military-HUD terminal chrome—even inside healthcare forms, CRUD admin tools, or dense B2B tables.

## What Anti-Slop Borrows (Stripped of Dogma)

- **Subject-grounded pre-flight** for new UI—paired with an explicit **subtraction list** (omitting Potemkin search, bells, stubbed menus, and ungrounded KPI strips).
- **Measurable optical and DOM engineering rules:** Gestalt proximity ratios (`intra-group < inter-group`), containment depth limits, `tabular-nums` on aligned/live figures, `45–75ch` prose measure (exempting tables/code), dark-mode luminance elevation, `min-w-0` flex/grid guards, `min-h-dvh`, concentric nested radii, and compositor-safe explicit transitions.
- **Rendered verification + source-only audit fallback** so repo-only reviews still catch concrete DOM, accessibility, and state defects.

## Differentiation

`anti-slop` is a **diagnostic and engineering discipline before it is an aesthetic generator**:

- Catches **both** first-order LLM defaults and second-order "taste-template" overcorrections.
- Separates falsifiable defects (comprehension, data truth, accessibility, optical strain, recovery, layout fragility) from valid style choices.
- Scales ceremony proportionally (4-line light check for small fixes; capped full findings + grouped 1-liners for screen reviews; 6-point pre-flight for new UI).
- Treats sameness across unrelated products as a failure in its own right, and uses random starting constraints to counter it.
- Preserves domain personality whenever it earns its place.
