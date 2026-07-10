# Codex Adapter

Install with the Skills CLI, which places the skill in your project's `.agents/skills/anti-slop/`:

```sh
npx skills add jiasshengg/anti-slop -a codex
```

Or copy `skills/anti-slop/` from this repo to `.agents/skills/anti-slop/` manually.

Invoke it by naming the skill:

```text
$anti-slop review this UI before implementing changes
```

Slash commands are optional adapters. The skill itself is `anti-slop` in `SKILL.md`; `/anti-slop` should only be used where that adapter has been configured.

Suggested Codex prompt:

```text
$anti-slop Redesign this screen. Separate product UX, visual styling, accessibility, design-system, and implementation concerns. Do not force one aesthetic.
```
