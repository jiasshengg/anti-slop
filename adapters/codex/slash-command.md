# `/anti-slop`

This is an optional slash-command adapter. The skill itself is `anti-slop` in `SKILL.md`.

Use this command text in environments that support custom slash commands.

```text
Use the anti-slop skill.

Task: $ARGUMENTS

Requirements:
- Treat `SKILL.md` as the source of truth for workflow and output format.
- Read the relevant anti-slop reference file before acting.
- Start with a brief context snapshot and assumptions.
- Separate product UX, visual styling, accessibility, design-system, and implementation concerns.
- Do not force one aesthetic.
- Identify concrete issues, not vague design advice.
- Use the finding format defined in `SKILL.md` for high-impact issues.
- Group minor findings instead of making the output performative.
- Inspect existing UI/code patterns before recommending new ones.
- Preserve useful personality while removing defects that harm task clarity, accessibility, trust, responsiveness, or implementation resilience.
- Report what was and was not verified in rendered UI.
```
