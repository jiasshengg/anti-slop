# Generic Agent Adapter

For agents without native skill support, paste this instruction before the task:

```text
Use the anti-slop skill. Treat SKILL.md as the source of truth. Do not force one aesthetic. Start with a context snapshot and assumptions. Separate timeless UI principles from style preferences, product UX from visual styling, and implementation concerns from design taste. Use the SKILL.md output format for high-impact findings and group minor findings. Reject vague advice and vague aesthetic bans unless translated into concrete review criteria.
```

Then provide the relevant reference file:

- `references/ui-principles.md` for design direction.
- `references/anti-slop-checklist.md` for UI audits.
- `references/component-review-checklist.md` for component reviews.
- `references/implementation-workflow.md` for coding work.
- `references/accessibility-checklist.md` for accessibility review.
- `references/design-system-rules.md` for system and token work.
