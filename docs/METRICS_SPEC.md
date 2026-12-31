# Product metrics and instrumentation

## North Star candidate
**Weekly Active Collaborative Workspaces (WACW):** distinct workspaces in a week where at least two distinct members complete a qualifying shared core workflow.

This reflects recurring collaborative value, not only accounts, sessions, or checklist interactions. Validate whether it correlates with longer-term customer value before adopting it as the official North Star.

## Primary experiment metric
**7-day activated-workspace rate.**

Numerator: eligible new workspaces that, within seven calendar days of signup, create at least one project, invite at least one teammate, and complete at least one qualifying shared core action.

Denominator: all eligible workspaces assigned at signup, analysed by original assignment (intention-to-treat). Exclude only pre-defined invalid/test workspaces and document exclusions before reading outcomes.

## Funnel
1. Signup completed
2. Email verified
3. First project created
4. Teammate invited
5. First shared workflow completed (activation)

Report each step by cohort, acquisition channel, and workspace segment.

## Guardrails

| Metric | Why it matters | Proposed investigation trigger |
|---|---|---|
| Day-14 collaborative retention | Avoid shallow first-week activation | Material decline vs control |
| Median time to value | Test whether value is reached sooner | No improvement despite checklist completion |
| Support contact rate | Detect confusion or broken setup | Material increase |
| Invite rejection / bounce | Protect invitation quality | Increase beyond normal variation |
| Project creation error rate | Protect critical workflow | Sustained regression |
| Checklist dismissal rate | Detect irrelevant / intrusive guidance | Segment by persona and source |

Set final thresholds using baseline distributions and customer risk tolerance.

## Event taxonomy

| Event | Trigger | Required properties | Avoid collecting |
|---|---|---|---|
| signup_completed | Workspace signup confirmed | workspace_id, pseudonymous user_id, timestamp, source, experiment_variant | Name, email, free text |
| email_verified | Verification confirmed | workspace_id, timestamp | Email |
| project_created | First project confirmed by server | workspace_id, pseudonymous project_id, timestamp | Project title/content |
| teammate_invite_sent | Invite service accepts request | workspace_id, pseudonymous invite_id, timestamp | Invitee email/message |
| teammate_invite_accepted | Invitee joins workspace | workspace_id, pseudonymous invite_id, timestamp | Invitee identity |
| shared_action_completed | Qualifying shared workflow completed | workspace_id, action_type, actor_count, timestamp | Task text/payload |
| onboarding_step_skipped | User skips a step | workspace_id, step_id, variant, timestamp | Personal data |
| onboarding_checklist_dismissed | Checklist dismissed | workspace_id, timestamp | Personal data |

## Data quality rules
- Use workspace_id as experiment unit; keep assignment stable.
- Deduplicate by event_id and enforce idempotent processing.
- Use server-confirmed events for completed actions.
- Store event timestamps in UTC; retain ingestion time separately.
- Monitor missing workspace IDs, late events, duplicates, and event ordering.
- Maintain a versioned event schema and a change owner.

## Reporting cuts
Control vs treatment, intention-to-treat; workspace segment; acquisition channel; signup week; invite acceptance; shared-action progression. Report retention on all assigned workspaces and clearly label conditional denominators.

## Interpretation cautions
Checklist completion is diagnostic, not success. Do not condition the primary analysis on treatment users who viewed the checklist. Segment comparisons are exploratory unless separately powered and pre-registered. A short experiment cannot establish long-term retention or revenue impact.
