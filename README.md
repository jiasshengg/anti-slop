# anti-slop

A portable AI agent skill for designing, reviewing, and implementing higher-quality frontend UI — without forcing a single aesthetic.

## Why

AI-generated UI tends to fail in predictable ways:

- Vague product framing and dashboards full of fake data
- Cards as the default wrapper with no real object boundaries
- Decorative gradients with no job to do
- Missing loading/empty/error states and inaccessible controls
- Brittle layouts and generic advice like "make it modern"

`anti-slop` catches these. It does **not** ban minimalism, gradients, cards, dense dashboards, or playful, opinionated design — it just asks whether each choice fits the product, the user's task, accessibility needs, the design system, and implementation constraints.

## Quick Start

Install with the [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add jiasshengg/anti-slop
```

Target a specific agent:

```sh
npx skills add jiasshengg/anti-slop -a claude-code
```

Then invoke it when designing, reviewing, or implementing UI:

```text
$anti-slop review this dashboard for generic AI UI issues before editing it
```

Where slash commands are supported:

```text
/anti-slop redesign this settings flow; preserve the current product personality
```

For agents without skill support, just mention it by name:

```text
Use the anti-slop skill. Separate product UX issues from visual styling and implementation concerns.
```

> `/anti-slop` is an optional slash-command adapter that expands to a prompt using the skill — it is not a separate skill. Configure it via `adapters/codex/slash-command.md` or adapt it for your agent.

## Manual Setup

The skill lives in `skills/anti-slop/` — that directory is the portable package. If your agent supports filesystem skills, copy it into the agent's skills directory (e.g. `.claude/skills/` or `.agents/skills/`). Keep `SKILL.md` and `references/` together.

If your agent has no skill support, provide `SKILL.md` plus only the reference file needed for the task.

## What's Inside

| Path | Purpose |
|------|---------|
| `skills/anti-slop/SKILL.md` | Skill entry point (source of truth) |
| `skills/anti-slop/references/ui-principles.md` | Durable UI principles, separated from style preferences |
| `skills/anti-slop/references/anti-slop-checklist.md` | Practical review checklist for AI-generated UI |
| `skills/anti-slop/references/component-review-checklist.md` | Component-level review criteria |
| `skills/anti-slop/references/implementation-workflow.md` | Workflow for designing or implementing frontend UI |
| `skills/anti-slop/references/accessibility-checklist.md` | Accessibility release-gate checks |
| `skills/anti-slop/references/design-system-rules.md` | Design-system guidance that keeps product personality |
| `skills/anti-slop/references/worked-review-example.md` | One complete, compact review example |
| `docs/debate-summary.md` | Background synthesis of the debate that shaped the skill |
| `docs/comparison-with-other-skills.md` | Benchmark comparison against other frontend/UI skills |
| `adapters/` | Usage notes for Codex, Claude, and generic agents |

## Core Rule

[skills/anti-slop/SKILL.md](skills/anti-slop/SKILL.md) is the source of truth; adapter docs and README examples defer to it.

Major critiques should use the finding format defined in `SKILL.md`. For concrete examples, see the [anti-slop checklist](skills/anti-slop/references/anti-slop-checklist.md) and the [worked review example](skills/anti-slop/references/worked-review-example.md).
