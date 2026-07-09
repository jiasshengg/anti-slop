# anti-slop

`anti-slop` is a portable AI agent skill for designing, reviewing, and implementing higher-quality frontend UI without forcing a single aesthetic.

The skill exists to stop common AI-generated UI failures: vague product framing, dashboards with fake data, cards used as default wrappers without object boundaries, decorative gradients without a job, missing states, inaccessible controls, brittle layouts, and generic advice such as "make it modern" or "make it beautiful".

It does not ban minimalism, gradients, cards, dense dashboards, editorial layouts, playful interfaces, or opinionated brand expression. It asks whether each choice fits the product, user task, accessibility needs, design system, and implementation constraints.

## What Is Included

- `SKILL.md`: portable skill entry point for AI agents.
- `references/ui-principles.md`: durable UI principles separated from style preferences.
- `references/anti-slop-checklist.md`: practical review checklist for AI-generated UI.
- `references/component-review-checklist.md`: component-level review criteria.
- `references/implementation-workflow.md`: workflow for designing or implementing frontend UI.
- `references/accessibility-checklist.md`: accessibility release-gate checks.
- `references/design-system-rules.md`: design-system guidance that does not erase product personality.
- `references/worked-review-example.md`: one complete compact review example.
- `docs/debate-summary.md`: background synthesis of the debate that shaped the skill.
- `docs/comparison-with-other-skills.md`: background benchmark comparison against other frontend/design/UI skills.
- `scripts/sync-mirror.sh`: refreshes `.agents/skills/anti-slop/` from `SKILL.md` and `references/`.
- `adapters/`: usage notes for Codex, Claude, and generic agents.
- `.agents/skills/anti-slop/`: Codex-compatible copy of the skill.

## Setup

Use the repo root as the portable skill package: keep `SKILL.md` and `references/` together.

After this repo is pushed to GitHub, users with the Skills CLI can install from the repository:

```sh
npx skills add jiasshengg/anti-slop
```

To target a specific agent, use the agent flags supported by your installed Skills CLI version, for example:

```sh
npx skills add jiasshengg/anti-slop -a claude-code
```

For Codex, copy or keep the mirrored skill at:

```text
.agents/skills/anti-slop/
```

After editing `SKILL.md` or `references/`, run:

```sh
scripts/sync-mirror.sh
```

For other agents, install the repo as a skill if the agent supports filesystem skills. If not, provide `SKILL.md` plus only the reference file needed for the task.

Slash commands are optional. To use `/anti-slop`, configure the prompt text in `adapters/codex/slash-command.md` or adapt it for your agent.

## Invocation

Use the skill when asking an agent to design, review, or implement frontend UI:

```text
$anti-slop review this dashboard for generic AI UI issues before editing it
```

Where slash commands are supported:

```text
/anti-slop redesign this settings flow; preserve the current product personality
```

`/anti-slop` is an optional slash-command adapter that expands to a prompt using the `anti-slop` skill; it is not a separate skill.

For generic agents, mention the skill by name:

```text
Use the anti-slop skill. Separate product UX issues from visual styling and implementation concerns.
```

## Core Rule

Source of truth: [SKILL.md](SKILL.md). The `.agents/skills/anti-slop/` copy should stay identical to the portable `SKILL.md` and `references/`.

Major critiques should use the finding format defined in [SKILL.md](SKILL.md). For concrete examples, see [references/anti-slop-checklist.md](references/anti-slop-checklist.md) and [references/worked-review-example.md](references/worked-review-example.md).
