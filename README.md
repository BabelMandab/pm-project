# Orbit — Product Growth & Activation Case Study

**An end-to-end Product Manager portfolio case study, supported by a working product analytics dashboard.**

Orbit is a fictional B2B SaaS workspace product. This case tackles a common product growth problem: new users sign up, but too few reach the first collaborative outcome that makes the product valuable.

The repository demonstrates the complete PM loop: frame the problem, identify user needs, choose a focused intervention, write an executable PRD, define instrumentation, evaluate an A/B experiment, make roadmap trade-offs, and plan a safe launch.

> **Evidence note:** Orbit, its customer problem, and the included user-level dataset are fictional and synthetic. The experiment is a simulated portfolio exercise, not a real customer study or a claim of production impact. Research themes are hypotheses to validate, not fabricated interview findings.

## Product challenge

New workspaces can stall between account creation and the first successful team workflow. The proposed intervention is a contextual setup guide that helps a workspace owner complete three meaningful steps: create a first project, invite a teammate, and complete one shared action.

**Activation definition:** a newly created workspace is activated when, within seven calendar days of signup, it creates its first project, invites at least one teammate, and completes one core shared workflow.

**North Star candidate:** Weekly Active Collaborative Workspaces (WACW) — workspaces with at least two distinct members completing a shared core workflow in a week.

## Simulated experiment snapshot

The checked-in synthetic dataset contains 2,400 workspace records, split evenly between control and treatment.

| Measure | Control | Guided setup |
|---|---:|---:|
| Workspaces | 1,200 | 1,200 |
| 7-day activation | 34.5% | 38.7% |
| Day-14 retention | See dashboard | See dashboard |
| Median time to value | See dashboard | See dashboard |

**Simulated absolute uplift:** +4.17 percentage points. **Two-sided p-value:** 0.0341. The synthetic analysis demonstrates how to calculate and communicate an experiment result; it is not proof that guided onboarding improves a real product. A live decision still requires validated event collection, a measured baseline, pre-registered sample size, and guardrail review.

## Product analytics dashboard

The dashboard reads `data/dashboard_metrics.json` and includes the activation funnel, experiment comparison, segment breakdown, and an editable business-impact scenario.

Run a static server from the repository root:

```bash
python3 -m http.server 8000
```

Open [http://localhost:8000/dashboard/](http://localhost:8000/dashboard/).

## Reproduce the analysis

```bash
python3 analytics/generate_dataset.py
python3 analytics/analyze_experiment.py
python -m unittest discover -s tests -v
```

The generator uses a fixed seed and Python's standard library. The analysis reports conversion rates, absolute and relative uplift, a two-proportion z-test, a 95% interval, and segment-level outcomes. No API key or paid analytics platform is needed.

## Portfolio walkthrough

| PM capability | Evidence in this repository |
|---|---|
| Product strategy | Problem framing, users, JTBD, opportunity solution tree, positioning |
| Customer discovery | Hypothesis-led research plan, interview guide, synthesis framework |
| Prioritisation | RICE scoring, explicit trade-offs, Now / Next / Later roadmap |
| Product execution | PRD, user stories, acceptance criteria, edge cases, UX flow |
| Product analytics | Metric tree, event taxonomy, funnel, segments, retention, SQL |
| Experimentation | Hypothesis, randomisation, guardrails, decision rule, statistical readout |
| Go-to-market | Phased rollout, enablement, support readiness, rollback |
| Stakeholder management | Decision log, launch brief, interview walkthrough |

## Key product decisions

1. Optimise for the first collaborative outcome, not vanity signup volume.
2. Use a contextual checklist rather than a generic product tour.
3. Keep the checklist skippable and preserve user control.
4. Measure workspace activation and guardrails, not clicks alone.
5. Randomise at workspace level and analyse by original assignment.
6. Keep all simulated results clearly labelled; do not claim synthetic data proves real-world impact.

## Repository map

```text
docs/
  PRODUCT_STRATEGY.md       Problem framing, users, JTBD, opportunity tree
  RESEARCH_PLAN.md          Discovery questions and validation approach
  PRD.md                    Requirements, user stories and acceptance criteria
  UX_FLOW.md                Onboarding flow and interaction states
  METRICS_SPEC.md           North Star, activation and event taxonomy
  METRIC_TREE.md            Metric decomposition and diagnostic levers
  EXPERIMENT_PLAN.md        A/B design, analysis and guardrails
  ROADMAP.md                RICE prioritisation and delivery sequence
  LAUNCH_PLAN.md            Rollout, enablement and rollback
  STAKEHOLDER_UPDATE.md     Executive product update
  DECISION_LOG.md           Important product decisions
  INTERVIEW_WALKTHROUGH.md  How to present the case study
analytics/
  generate_dataset.py       Deterministic synthetic data generator
  analyze_experiment.py     Reproducible experiment analysis
  queries.sql               Example product analytics SQL
data/
  experiment_users.csv      Synthetic workspace-level experiment data
  dashboard_metrics.json    Dashboard-ready aggregate metrics
dashboard/
  index.html                Product review dashboard
  styles.css
  app.js
tests/
  test_analysis.py          Statistical analysis checks
```

## How to present this in an interview

Lead with the user problem and activation definition. Explain why a collaborative workflow is a stronger value signal than account creation, what evidence you would gather before committing to the solution, how you would protect against misleading experiment results, and what you would do if the primary metric improved while a guardrail regressed.

The important PM skill demonstrated here is **decision quality**, not the number of documents or charts.

## License

MIT. The case study and dataset are for learning and portfolio demonstration.
