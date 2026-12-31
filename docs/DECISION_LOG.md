# Product decision log

## D-001 — Optimise collaborative activation, not signup completion
**Decision:** Define the first collaborative workflow as the activation value moment.
**Context:** Signup measures acquisition completion but not realisation of core collaborative value.
**Consequences:** Requires workspace-level event instrumentation. Some solo evaluators may not activate; report segments and validate the metric.

## D-002 — Choose a contextual checklist before a generic tour
**Decision:** Test a short, skippable checklist tied to concrete outcomes.
**Context:** Feature exposure does not guarantee meaningful work.
**Consequences:** Requires stateful progress and reliable server events. Monitor dismissal and frustration.

## D-003 — Keep invitations optional
**Decision:** Never gate product access on inviting a teammate.
**Context:** Users may evaluate alone or not have a colleague ready.
**Consequences:** Activation measures collaboration, but UX preserves a solo path. Analyse this segment rather than forcing behavior.

## D-004 — Use workspace-level randomisation
**Decision:** Assign by workspace, not individual user or session.
**Context:** Members in one workspace share onboarding; user-level assignment risks contamination.
**Consequences:** Requires persistent assignment and workspace-level experiment analysis.

## D-005 — Treat synthetic results as a method demonstration
**Decision:** Label included data and metrics as synthetic portfolio material.
**Context:** The repository demonstrates PM reasoning without access to real customer data.
**Consequences:** Dashboard findings cannot support claims about market demand, interviews, or production lift.
