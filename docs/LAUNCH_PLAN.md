# Launch plan: Guided setup

## Objective
Release guided setup to eligible new workspaces in a controlled way, improve the first collaborative outcome, and establish an operationally safe path to wider rollout.

## Launch phases

| Phase | Exposure | Activities | Exit criteria |
|---|---:|---|---|
| Internal validation | Internal only | Test events, accessibility, error states, assignment | No critical defects; event parity confirmed |
| Employee / design partner | Small opt-in cohort | Observe sessions, collect feedback | Usability issues resolved; support ready |
| Controlled experiment | 50/50 eligible workspaces | Run pre-registered test and monitor guardrails | Sample and follow-up complete |
| Wider rollout | 25% → 50% → 100% | Expand after review at each gate | Primary outcome and guardrails acceptable |

## Functional readiness
- Feature flag can disable treatment without deployment.
- Workspace-level experiment assignment is stable.
- Project, invite, and shared-action states reconcile with server-confirmed events.
- Dismissal and skip preferences persist.
- Error, retry, and empty states are implemented.
- Analytics data quality is reviewed.

## Go / no-go checklist
- [ ] Product, design, engineering, data, and support owners identified
- [ ] Activation metric and exclusions signed off
- [ ] Sample-size and run-time plan approved
- [ ] Event schema validated in staging
- [ ] Accessibility and privacy review passed
- [ ] Support FAQ and escalation path ready
- [ ] Rollback switch tested
- [ ] Monitoring owners assigned

## Enablement FAQ
- Why does this checklist appear? It offers optional guidance to get a first team workflow working.
- Can users skip it? Yes. Skipping does not restrict product access.
- What counts as complete? Only an underlying product action confirmed by the server.
- What if an invite is pending? The UI shows pending and does not count activation.
- How can support report a defect? Include workspace ID and timestamp; do not share personal data in issue reports.

## Monitoring
Review assignment balance and event completeness; project and invitation errors; activation and funnel progression; support contact and dismissal; and guardrails vs control.

## Rollback
Pause new treatment assignments if a critical workflow regresses, event collection invalidates measurement, privacy/accessibility issues emerge, or support burden breaches the pre-agreed threshold. Rollback removes the guided surface; it must not delete data or undo user-created work.
