# UX flow: First collaborative outcome

## Primary flow

New workspace created → Home / empty state → Contextual setup checklist → Create first project → Project confirmed → Invite a teammate (optional) → Invite sent / accepted → Complete first shared workflow → Activation achieved → Checklist completed.

## Interaction states

| State | UI behavior | Product event |
|---|---|---|
| Not started | Show next useful action | onboarding_checklist_viewed |
| In progress | Highlight current step | onboarding_step_started |
| Server-confirmed completion | Mark step complete | onboarding_step_completed |
| Invite pending | Explain pending state | teammate_invite_sent |
| Invite accepted | Continue to shared action | teammate_invite_accepted |
| Skipped | Preserve choice and continue | onboarding_step_skipped |
| Dismissed | Hide checklist; offer quiet resume | onboarding_checklist_dismissed |
| Error | Explain failure and offer retry | onboarding_action_failed |
| Activated | Confirm value moment; stop setup prompts | workspace_activated |

## Proposed working copy
- Project step: “Create a first project” — “Start with one real piece of work your team needs to complete.”
- Invite step: “Bring in one teammate” — “Invite someone who will help move this project forward.”
- Shared action: “Complete a first team action” — “Assign, update, or complete one meaningful task together.”

These are copy proposals, not final brand copy.

## Accessibility and control
- All actions are keyboard reachable and have visible focus.
- Step status is conveyed through text and iconography, not color alone.
- Progress changes are announced to assistive technology.
- Checklist can be dismissed without loss of work.
- No forced modal or timed interruption.
- Mobile layout keeps the primary task visible without covering the workspace.
