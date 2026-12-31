# Experiment plan: Contextual guided setup

## Hypothesis
For eligible new Orbit workspaces, a contextual, skippable three-step setup checklist will increase the 7-day activated-workspace rate versus current onboarding because it clarifies the next valuable action and makes collaboration feel relevant.

## Design
- Randomisation unit: workspace.
- Allocation: 50% control / 50% treatment.
- Population: new eligible workspaces during enrolment.
- Control: current onboarding.
- Treatment: current onboarding plus guided setup.
- Analysis: intention-to-treat using original workspace assignment.
- Assignment: stable and persisted across sessions, devices, and members.

## Metrics
Primary: 7-day activated-workspace rate.

Secondary: funnel progression, median time to first shared workflow, checklist completion and dismissal (diagnostic only).

Guardrails: day-14 collaborative retention, support contact rate, invite rejection/bounce, project error rate, and workspace deletion.

## Sample size and run time
Use the measured baseline conversion from the current product to calculate sample size before launch. The synthetic portfolio data contains 1,200 workspaces per arm to demonstrate analysis; it is not a substitute for a real power calculation based on actual traffic and baseline variance.

A reasonable planning starting point is alpha = 0.05 (two-sided), power = 80%, and a pre-agreed minimum detectable effect. Estimate required workspaces per arm, then add the seven-day outcome window and cover weekday / seasonal variation. Do not stop early because a dashboard briefly turns green unless a safety guardrail is breached.

## Assignment and contamination
Assign by workspace at creation, not per user or session. Persist assignment. Exclude internal/test workspaces before assignment. Track cross-workspace users. Analyse by original assignment even if a user never views the checklist.

## Analysis plan
1. Validate event quality, assignment balance, and eligibility.
2. Compute conversion in each arm and absolute percentage-point uplift.
3. Report relative uplift separately.
4. Calculate a two-sided two-proportion z-test and confidence interval.
5. Inspect pre-specified guardrails.
6. Segment descriptively; do not over-interpret underpowered cuts.
7. Document anomalies, exclusions, and deviations.

## Decision rule
- **Widen rollout:** primary metric improves by the agreed practical threshold, uncertainty is acceptable, and no guardrail has material regression.
- **Iterate:** positive but inconclusive signal or one clear friction point suggests a focused improvement.
- **Do not ship:** no meaningful benefit, material guardrail regression, or the checklist creates pressure / low-quality invitations.

Statistical significance alone is not sufficient; product impact, cost, reversibility, and guardrails matter.

## Risks and mitigations

| Risk | Mitigation |
|---|---|
| Seasonality / channel imbalance | Concurrent randomisation and balance checks |
| Multiple users in one workspace | Workspace-level assignment and analysis |
| Delayed events | Define event-time windows and late-arrival handling |
| Novelty effect | Follow day-14 behavior and later cohorts |
| Shallow checklist completion | Use shared workflow as activation, not clicks |
| Metric peeking | Pre-register sample and analysis window |

## Portfolio readout
The dashboard displays synthetic A/B data. A real launch decision requires a product baseline, validated event collection, pre-registered sample size, and customer-safe experimentation.
