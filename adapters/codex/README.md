# Codex Adapter

Install or copy the skill to:

```text
.agents/skills/anti-slop/
```

The Codex-compatible copy in this repo is already present at that path.

Invoke it by naming the skill:

```text
$anti-slop review this UI before implementing changes
```

Slash commands are optional adapters. The skill itself is `anti-slop` in `SKILL.md`; `/anti-slop` should only be used where that adapter has been configured.

Suggested Codex prompt:

```text
$anti-slop Redesign this screen. Separate product UX, visual styling, accessibility, design-system, and implementation concerns. Do not force one aesthetic.
```
