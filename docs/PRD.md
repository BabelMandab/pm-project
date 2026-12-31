# Product requirements: Guided setup

**Status:** Proposed MVP  
**Product:** Orbit  
**Owner:** Product Management  
**Target cohort:** brand-new workspaces  
**Primary metric:** 7-day activated-workspace rate

## 1. Summary
Introduce a contextual, skippable setup checklist that guides a new workspace owner through creating a first project, inviting at least one teammate, and completing one shared core workflow. The goal is to help new users reach value sooner, not to maximise checklist clicks.

## 2. Problem and user value
New workspace owners may not know which actions make the product useful. A generic product tour explains features but does not necessarily help users complete a real job. Guided setup connects each suggested action to a concrete outcome and preserves user freedom.

## 3. Goals
- Increase the share of new workspaces activated within seven calendar days.
- Reduce median time from signup to first shared workflow.
- Increase the share of new workspaces with a collaborative action in days 8–14.
- Keep support contact rate, invitation quality, and setup abandonment within guardrails.

## 4. Non-goals
- Mandatory invitations or gated product access.
- A full onboarding redesign.
- A template marketplace or workflow automation builder.
- Changing pricing, plan entitlements, or permission models.
- Treating checklist completion as activation.

## 5. User stories
**Workspace owner:** When I create a workspace for a team, I want a clear path to my first useful project and teammate contribution so that I can see value before setup becomes another task.

**Invited teammate:** When a colleague invites me, I want to understand the project and what is expected of me so that I can contribute without learning the whole product first.

## 6. Functional requirements

### FR-1: Eligibility
- Show the experience only to eligible new workspaces in the treatment cohort.
- Do not show it to existing workspaces or users who have already completed activation.
- Experiment assignment remains stable at workspace level.

### FR-2: Contextual checklist
- Display three steps: create a project, invite a teammate, complete a shared action.
- Each step has an outcome-oriented title, concise explanation, and one primary action.
- Show completed, current, and remaining states.
- Do not mark a step complete until its server-confirmed event arrives.

### FR-3: Progressive guidance
- After project creation, suggest inviting a teammate with context about the project.
- After invitation acceptance, guide the owner toward the first shared core action.
- Do not block future steps when a user has another valid route.

### FR-4: User control
- Allow dismissal and later resumption.
- Allow skipping any step.
- Dismissal does not affect access, pricing, or feature availability.
- Respect workspace-level preferences across sessions.

### FR-5: Measurement
- Emit events in the metrics specification with stable workspace and experiment identifiers.
- Do not send names, message text, email addresses, or project content in analytics events.
- Preserve event timestamps and deduplication identifiers.

## 7. Acceptance criteria

| ID | Given | When | Then |
|---|---|---|---|
| AC-01 | Eligible new workspace in treatment | Owner opens home | Checklist is visible |
| AC-02 | Owner creates first project | Server confirms creation | Project step changes to completed |
| AC-03 | Project step completed | Owner opens next step | Invite action is shown with context |
| AC-04 | Invitation is sent | Server confirms invitation | Invite step shows sent / pending state |
| AC-05 | Invitee accepts and shared action completes | Events arrive | Shared-action step completes |
| AC-06 | Owner dismisses checklist | Owner returns later | Checklist stays hidden unless resumed |
| AC-07 | Owner skips a step | Session refreshes | Skip persists and product remains usable |
| AC-08 | Workspace is in control cohort | Owner opens home | Existing onboarding remains unchanged |
| AC-09 | Duplicate event is received | Analytics processes it | Activation is counted once per workspace |
| AC-10 | User is not eligible | Home loads | Checklist is not rendered |

## 8. UX and content principles
Explain why an action is useful before asking the user to perform it. Use plain language and concrete verbs. Keep each step independently dismissible. Avoid false urgency, guilt, or forced collaboration. Provide a path for users evaluating Orbit alone.

## 9. Edge cases and failure behavior
- Project creation fails: keep the step incomplete and show a retryable error.
- Invite delivery is delayed: show pending rather than completed.
- Invite is rejected or expires: offer a safe resend path; do not auto-resend.
- Owner has no teammate ready: allow skipping and continuing solo.
- User belongs to multiple workspaces: assignment and activation remain workspace-scoped.
- Events arrive out of order: reconcile against server-confirmed workspace state.
- User dismisses on one device: dismissal preference syncs to the workspace.
- Workspace is deleted: exclude it according to pre-agreed retention policy.

## 10. Dependencies
Workspace and project events; invitation lifecycle events; shared workflow completion event; experiment assignment service; analytics pipeline; and design-system components for progress, empty state, and dismissal.

## 11. Release criteria
Event contract validated in staging; workspace-level assignment and deduplication tested; accessibility review passed; no critical defects in project creation or invitation; support team understands new states; experiment and rollback switches verified.

## 12. Open questions
1. Does activation require invite sent, invite accepted, or teammate contribution? The proposed definition requires a shared action and should be validated against real product value.
2. Should a solo user have a separate activation path?
3. What is the minimum event retention and privacy policy?
4. What sample size and runtime are required from actual baseline traffic?
