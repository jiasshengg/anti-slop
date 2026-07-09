# Debate Summary

This skill was synthesized from seven subagent perspectives:

- UI Fundamentals Researcher
- Product UX Designer
- Frontend Implementation Specialist
- Accessibility Reviewer
- Design System Reviewer
- Anti-AI-Slop Critic
- Skeptical Senior Designer

## Where The Subagents Agreed

- UI quality starts with product purpose, not surface polish.
- Timeless principles are not the same as style preferences.
- Accessibility is baseline usability, not a final compliance pass.
- State coverage is part of the design: loading, empty, error, disabled, selected, focused, long-content, permission, success, and destructive states.
- Implementation details affect perceived quality: brittle CSS, fake controls, layout shift, missing semantics, and unverified responsive behavior make even attractive UI feel unfinished.
- Design systems should encode component behavior, accessibility, density, state logic, and usage rules, not just colors and rounded corners.
- AI-generated UI often fails through fake specificity: generic SaaS copy, decorative dashboards, placeholder metrics, and layouts that only work with perfect demo content.
- Familiar patterns are not the problem. Unearned patterns are.

## Where They Disagreed

- **Whitespace and density:** Fundamentals and critics warned against cramped layouts, while product and skeptical perspectives argued dense expert tools can be higher quality than spacious ones.
- **Cards:** Critics warned about card spam; design-system review argued cards are valid for bounded repeated objects, modals, and surfaced tools.
- **Consistency:** Accessibility and design systems valued consistency; the skeptical designer warned that sameness can erase product fit and personality.
- **Decoration:** Critics treated decoration as suspicious; the skeptical designer defended personality when it supports brand, user enjoyment, domain recognition, or trust.
- **Abstraction:** Implementation and design-system perspectives favored reusable components; product and skeptical perspectives warned premature abstraction can freeze bad UX.
- **Novelty:** UI fundamentals valued familiar controls; skeptical and product perspectives allowed unusual layouts when they improve task fit or brand expression.

## Ideas Rejected

- "Make it modern." Rejected because it does not identify a user, defect, workflow, or quality criterion.
- "Make it premium." Rejected because it often becomes low contrast, giant spacing, dark gradients, or decorative glass when those choices are not tied to hierarchy, trust, or task clarity.
- "Add more cards." Rejected because wrappers do not create hierarchy or product structure.
- "Remove all personality." Rejected because sterile sameness is another kind of slop.
- "Ban gradients/cards/Inter/centered layouts." Rejected because fixed aesthetic bans overfit taste.
- "Accessibility can come later." Rejected because semantics, focus, contrast, labels, and state handling shape component architecture.
- "Mobile means stacking everything." Rejected because responsive design must preserve priority, grouping, and interaction.
- "Just use a chatbot." Rejected because repeatable, high-stakes, review-heavy, and comparison tasks often need structured controls.
- "A design system means every screen uses the same layout." Rejected because consistency is about predictable behavior and component contracts, not sameness.
- "Use animation for delight." Rejected unless motion explains state change, preserves orientation, confirms causality, or reduces perceived latency.

## Surviving Conclusions

- Start with the user's job and the product's stakes.
- Separate defects from taste. A defect harms comprehension, accessibility, task speed, trust, responsiveness, or implementation resilience.
- Use style as a product decision, not a default.
- Require concrete critique: issue, consequence, rejected generic fix, better move, tradeoff.
- Preserve personality when it has a job.
- Verify real states, real content, accessibility, and responsive behavior before calling UI high quality.
