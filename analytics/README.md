# Analytics workflow

1. Run `python3 analytics/generate_dataset.py` to regenerate the deterministic synthetic workspace table.
2. Run `python3 analytics/analyze_experiment.py` to produce dashboard aggregates and the experiment readout.
3. Open the dashboard through a local static server from the repository root.

The primary analysis is an intention-to-treat comparison using workspace as the randomisation unit. A two-sided two-proportion z-test is included as a teaching example. For a production experiment, calculate power using the measured baseline, pre-register the analysis, select a robust interval method, validate assignment and event quality, and analyse guardrails before making a rollout decision.

The data contains no real users or customer events.
