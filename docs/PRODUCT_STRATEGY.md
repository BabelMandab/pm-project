# Product strategy: Orbit activation

## Executive summary
Orbit is a fictional B2B team workspace product. Its acquisition motion brings users to signup, but the product's value is collaborative: a workspace becomes useful when a small team creates a project, invites a colleague, and completes a shared workflow. This case study focuses on the gap between account creation and that first collaborative outcome.

**Strategic choice:** prioritise a contextual, skippable setup checklist over a generic feature tour. It should make the next meaningful action obvious, shorten time to value, and help the owner invite a teammate when collaboration is relevant.

**Evidence boundary:** this portfolio simulation uses synthetic data. Research statements below are hypotheses to validate, not interview findings.

## Product context
- Product: Orbit, a B2B SaaS workspace for small teams coordinating recurring work.
- Primary champion: team lead or operations manager.
- New-user persona: workspace owner setting up a workspace for a team.
- Core value moment: two or more people complete a shared workflow in one workspace.
- Business objective: improve the share of acquired workspaces that become retained collaborative teams.

## Problem statement
New workspace owners can create an account without understanding which setup actions lead to value. They may encounter an empty state, postpone inviting colleagues, or explore features without completing a real task. The result is a gap between signup intent and collaborative activation.

**How might we help a new workspace owner reach the first collaborative outcome within seven days, without adding setup friction or pressuring users to invite people before they understand the value?**

## Users and jobs to be done

| Segment | Job to be done | Friction hypothesis to validate | Product implication |
|---|---|---|---|
| Solo founder / owner | Set up a repeatable workflow with a small team | Empty workspace; unclear first action | Role-aware examples and a sample project |
| Operations lead | Coordinate work and make progress visible | Needs teammates and a shared operating rhythm | Invite prompt tied to a concrete task |
| Functional manager | Make adoption easy for an existing team | Unsure which features matter first | Short guided path with clear completion states |

- When I create a workspace, help me understand the smallest useful setup so I can get a real outcome before I lose momentum.
- When I am ready to collaborate, make it easy to invite the right teammate with enough context for them to contribute.
- When I return to unfinished setup, show me what is complete and what remains without forcing a tour.

## Opportunity solution tree

**Desired outcome:** increase the 7-day activated-workspace rate while protecting early retention and user trust.

1. Help owners understand the first useful workflow.
   - Guided checklist with three outcome-oriented steps.
   - Role-specific starter templates.
2. Help owners bring a teammate into a meaningful task.
   - Invite action embedded after a project is created.
   - Clear explanation of what invited teammates can do.
3. Reduce the cost of returning to setup.
   - Persistent progress state.
   - Resume from the next incomplete step.
4. Reduce confusion and unwanted pressure.
   - Skip / dismiss controls.
   - No forced invite gate and no misleading progress.

## Options considered

| Option | Expected value | Effort | Risk / limitation | Decision |
|---|---|---|---|---|
| Generic feature tour | Medium | Medium | Optimises exposure, not value | Do not lead with it |
| Contextual setup checklist | High | Medium | Needs reliable event tracking | **MVP choice** |
| Full template marketplace | Medium-high | High | More content and maintenance | Later |
| Mandatory teammate invite | Unclear | Low | Could hurt trust and solo evaluation | Reject |

## Strategy and positioning
**Positioning:** Orbit helps small teams turn a new workspace into a working team process, one clear step at a time.

The checklist is not a growth gimmick. It should scaffold the user's first task. A user can skip it, return later, and use the product without inviting anyone.

## Goals and non-goals

### Goals
- Improve 7-day activated-workspace rate.
- Reduce median time to first shared workflow.
- Improve the share of new workspaces reaching a second-week collaborative action.
- Keep support contact rate and setup abandonment within agreed guardrails.

### Non-goals
- Redesign the entire information architecture.
- Force users to invite teammates.
- Build a template marketplace in the first release.
- Optimise checklist clicks as a standalone goal.
- Claim long-term retention improvement from a short activation experiment.

## Assumptions to validate
1. New owners can identify the first project but are unsure of the next collaborative step.
2. A clear, skippable path reduces ambiguity rather than adding cognitive load.
3. Inviting a teammate after a project exists is more relevant than asking immediately at signup.
4. A completed shared workflow is a stronger signal of value than checklist completion.

## Risks
- The activation definition may exclude legitimate solo evaluation; segment reporting is required.
- Experiment contamination can occur if teammates belong to multiple workspaces.
- A checklist could increase shallow completion without sustained use.
- A better activation rate can be offset by worse support burden or week-two retention.

## Decision
Ship a small, measurable guided-setup experience behind an experiment flag. Keep current onboarding as control. Expand only when activation improves and guardrails remain healthy.
