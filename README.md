# Orbit - Product Growth & Activation Case Study

A product manager end-to-end case study, supported by a working analytics dashboard.

Orbit is a fictional B2B SaaS workspace product. This portfolio project tackles a common growth problem: new users sign up, but too few reach the first collaborative outcome that makes the product valuable.

The project demonstrates problem framing, customer discovery planning, product prioritisation, a delivery-ready PRD, product analytics, experimentation, roadmap decisions, and launch planning.

> Evidence note: Orbit and its user-level dataset are fictional and synthetic. This experiment is a portfolio simulation, not a real customer study or a claim of production impact.

## Product challenge

New workspaces often stall between account creation and their first successful team workflow. The proposed intervention is a contextual setup guide to help an owner create a first project, invite a teammate, and complete one shared action.

**Activation:** within seven calendar days of signup, a workspace creates its first project, invites at least one teammate, and completes one core shared workflow.

**North Star candidate:** Weekly Active Collaborative Workspaces - workspaces with at least two distinct members completing a shared core workflow in a week.

## Product analytics dashboard

Run `python3 -m http.server 8000` from the repository root and open http://localhost:8000/dashboard/.

## Reproduce the analysis

`python3 analytics/generate_dataset.py`

`python3 analytics/analyze_experiment.py`

The dataset is deterministic and generated using the Python standard library. The analysis reports activation rates, uplift, a two-proportion z-test, and segment-level outcomes.

## Portfolio walkthrough

- Product strategy, problem framing, users, JTBD, opportunity solution tree
- Discovery plan and customer interview guide
- PRD, user stories, acceptance criteria and UX flow
- North Star metric, activation definition and instrumentation spec
- A/B experiment design, guardrails and decision rule
- RICE prioritisation, roadmap, launch plan and stakeholder update

## Evidence and limitations

The dataset and findings are simulated. Use this repository to explain how you would make and validate a product decision, not to claim real-world product impact. The critical PM skill is decision quality: define the value moment, test the smallest useful intervention, measure guardrails, and adapt based on evidence.
