# anti-slop

A portable AI agent skill for designing, reviewing, and building frontend UI — without forcing one aesthetic.

## Why

AI-generated UI tends to fail in predictable ways:

- Unrequested hero banners and fake KPI rows wrapped around utility apps
- Dead controls (search bars, notification bells, and menus wired to nothing)
- Nested card borders, uniform spacing, and layouts tested only with 3 neat demo items
- Missing loading/empty/error states, broken overflow, and inaccessible markup
- Unrelated products sharing the same palette, type, and layout, even when each screen looks fine alone
- Overcorrecting with rigid "taste" templates (giant serifs, low-contrast gray, or gratuitous motion) that hurt daily usability

`anti-slop` catches both generic defaults and overcorrected templates. It does **not** ban cards, gradients, `Inter`, `shadcn/ui`, minimalism, dense dashboards, or bold visual personality — it checks whether each choice fits the user's task, data reality, accessibility, and codebase.

## Quick Start

Install with the [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add jiasshengg/anti-slop
```

Use it when building, redesigning, or reviewing UI:

```text
Use anti-slop to review this dashboard before editing it.
$anti-slop redesign this settings flow; preserve the current product personality
```

**Manual setup:** Copy `skills/anti-slop/` into `.agents/skills/anti-slop/` (Codex, Antigravity, Gemini CLI) or `.claude/skills/anti-slop/` (Claude Code). For agents without skill support, paste `skills/anti-slop/SKILL.md` plus the relevant file from `references/`.

## What's Inside

| Path | Purpose |
|------|---------|
| [skills/anti-slop/SKILL.md](skills/anti-slop/SKILL.md) | Skill entry point and source of truth |
| `skills/anti-slop/references/visual-direction.md` | Choosing a direction for new UI, guidance per surface type, and render critique |
| `skills/anti-slop/scripts/deal.py` | Deals random starting constraints so new designs do not all share one look (Python 3, no dependencies) |
| `skills/anti-slop/references/anti-slop-checklist.md` | Post-render audit checklist for defaults, overcorrections, convergence, and edge data |
| `skills/anti-slop/references/ui-principles.md` | Durable UI principles, observable tests, and tradeoffs |
| `skills/anti-slop/references/component-review-checklist.md` | Component contracts, surface choice, mutations, and URL state |
| `skills/anti-slop/references/implementation-workflow.md` | Pre-flight, DOM/CSS resilience, and verification |
| `skills/anti-slop/references/accessibility-checklist.md` | Accessibility release gates and fast JSX/CSS checks |
| `skills/anti-slop/references/design-system-rules.md` | Semantic tokens, dark-mode calibration, and personality rules |
| `skills/anti-slop/references/worked-review-example.md` | Calibrated output examples by task size |
| `docs/` | Background debate summary and comparison with other skills |
