# Claude Adapter

Install the skill as a personal Claude Code skill when possible:

```text
~/.claude/skills/anti-slop/
```

or as a project-local Claude Code skill:

```text
<project>/.claude/skills/anti-slop/
```

If filesystem skills are unavailable, paste `SKILL.md` plus the relevant reference files into Claude.

Invocation examples:

```text
$anti-slop audit this frontend implementation for generic AI UI issues.
```

Where a slash-command adapter has been configured:

```text
/anti-slop improve this dashboard without forcing minimalism or a default SaaS look.
```

When Claude cannot load the whole repository, provide `SKILL.md` first, then add only the reference needed for the task:

- Overall review: `references/anti-slop-checklist.md`
- Implementation: `references/implementation-workflow.md`
- Accessibility: `references/accessibility-checklist.md`
- Design systems: `references/design-system-rules.md`

Treat `SKILL.md` as the source of truth. Ask Claude to start with a context snapshot, state assumptions, and report what was or was not verified. For high-impact findings, require the output format defined in `SKILL.md`.
