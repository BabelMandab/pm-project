# Stakeholder update

**Subject:** Guided setup — problem framing, proposed test, and decision gates

## What we are solving
New Orbit workspaces can complete signup without reaching a first collaborative outcome. We propose helping owners create a project, invite a teammate, and complete a shared workflow within their first seven days.

## What we are proposing
A contextual, skippable three-step checklist, tested against current onboarding in a workspace-level experiment. It will not force invitations or block access.

## How we will measure success
Primary: 7-day activated-workspace rate, defined using server-confirmed project creation, teammate invitation, and shared-action completion.

Guardrails: day-14 collaborative retention, support contact rate, invitation quality, project error rate, and checklist dismissal.

## What we need before launch
- Data: confirm baseline, instrumentation quality, and sample size.
- Engineering: stable assignment, feature flag, event contract, and rollback.
- Design: prototype validation, accessibility, and content.
- Support / Success: FAQ, escalation path, and feedback loop.

## Risks
The checklist may optimise task completion without increasing sustained collaboration. Some users may be evaluating Orbit alone. Preserve a solo path, read the experiment by original assignment, and avoid claiming long-term impact from a short test.

## Decision requested
Approve discovery and prototype validation first. Commit to the controlled experiment only after the event contract, baseline, and sample-size plan are validated. The portfolio dashboard uses synthetic data and is not evidence of actual customer impact.
