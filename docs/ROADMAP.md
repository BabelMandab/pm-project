# Product roadmap and prioritisation

## Prioritisation approach
RICE = (Reach × Impact × Confidence) ÷ Effort. Scores below are illustrative assumptions for a hypothetical quarter, not measured demand or committed delivery estimates.

| Initiative | Reach / quarter | Impact (1–3) | Confidence | Effort (person-weeks) | RICE |
|---|---:|---:|---:|---:|---:|
| Contextual guided setup | 8,000 | 2.0 | 0.80 | 3 | 4,267 |
| Invite-context improvements | 5,000 | 1.5 | 0.70 | 2 | 2,625 |
| Role-based starter templates | 6,000 | 1.2 | 0.65 | 4 | 1,170 |
| Admin onboarding analytics | 1,500 | 1.0 | 0.75 | 3 | 375 |

Guided setup is the first choice because it addresses the hypothesised activation bottleneck with a bounded change and measurable outcome. Invite-context improvements are a likely follow-up if discovery confirms invitation hesitation.

## Now / Next / Later

### Now — Prove the activation path
- Validate event definitions and current baseline.
- Interview new owners and inactive workspaces.
- Prototype and usability-test the three-step checklist.
- Launch a controlled experiment behind a feature flag.
- Review primary metric and guardrails with engineering, design, data, and support.

### Next — Improve relevance
- Tailor prompts by workspace role / use case.
- Improve invitation context and pending states.
- Test starter templates for the strongest validated segment.
- Test lifecycle nudges only after consent and fatigue guardrails are defined.

### Later — Scale the onboarding system
- Self-serve setup analytics for workspace admins.
- Integration / import paths where research shows setup friction.
- Personalised recommendations based on observed workflow, with transparent controls.

## Dependencies
Event schema and data pipeline; stable experiment assignment; design-system components and accessibility; project, invitation, and shared-workflow APIs; support and success enablement.

## Explicit trade-offs
Defer the template marketplace until the core path is validated. Do not force invitations: solo evaluation matters for trust. Do not optimise checklist completion over collaborative value. Reserve capacity for instrumentation and analysis.
