-- Example warehouse queries for a workspace-level activation funnel.
-- Adapt SQL date and boolean functions to the target warehouse.

-- 7-day activation by experiment arm (intention-to-treat).
SELECT
  experiment_variant,
  COUNT(DISTINCT workspace_id) AS assigned_workspaces,
  COUNT(DISTINCT CASE WHEN project_created_at <= signup_at + INTERVAL '7 day'
    AND teammate_invited_at <= signup_at + INTERVAL '7 day'
    AND shared_action_completed_at <= signup_at + INTERVAL '7 day'
    THEN workspace_id END) AS activated_workspaces,
  1.0 * COUNT(DISTINCT CASE WHEN project_created_at <= signup_at + INTERVAL '7 day'
    AND teammate_invited_at <= signup_at + INTERVAL '7 day'
    AND shared_action_completed_at <= signup_at + INTERVAL '7 day'
    THEN workspace_id END) / NULLIF(COUNT(DISTINCT workspace_id), 0) AS activation_rate
FROM analytics.workspace_experiment_assignment
GROUP BY experiment_variant;

-- Funnel progression by segment and experiment arm.
SELECT segment, experiment_variant,
  COUNT(DISTINCT workspace_id) AS signups,
  COUNT(DISTINCT CASE WHEN email_verified_at IS NOT NULL THEN workspace_id END) AS verified,
  COUNT(DISTINCT CASE WHEN project_created_at IS NOT NULL THEN workspace_id END) AS project_created,
  COUNT(DISTINCT CASE WHEN teammate_invited_at IS NOT NULL THEN workspace_id END) AS teammate_invited,
  COUNT(DISTINCT CASE WHEN shared_action_completed_at IS NOT NULL THEN workspace_id END) AS shared_action_completed
FROM analytics.workspace_activation_facts
GROUP BY segment, experiment_variant;

-- Day-14 retention among all assigned workspaces, not only checklist completers.
SELECT experiment_variant,
  COUNT(DISTINCT workspace_id) AS assigned_workspaces,
  COUNT(DISTINCT CASE WHEN collaborative_action_day_8_to_14 = TRUE
    THEN workspace_id END) AS retained_workspaces
FROM analytics.workspace_retention_facts
GROUP BY experiment_variant;
