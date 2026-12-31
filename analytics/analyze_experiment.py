#!/usr/bin/env python3
"""Analyse Orbit's synthetic workspace-level onboarding experiment."""
import csv
import json
import math
from collections import defaultdict
from pathlib import Path
from statistics import NormalDist

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "experiment_users.csv"
OUT = ROOT / "data" / "dashboard_metrics.json"


def rate(successes, total):
    """Return a conversion rate after validating the numerator and denominator."""
    if total < 0:
        raise ValueError("Total observations cannot be negative.")
    if successes < 0 or successes > total:
        raise ValueError("Successes must be between zero and total observations.")
    return successes / total if total else 0.0


def median(values):
    values = sorted(values)
    if not values:
        return None
    mid = len(values) // 2
    return values[mid] if len(values) % 2 else (values[mid - 1] + values[mid]) / 2


def test_proportions(x1, n1, x2, n2):
    """Compare two independent proportions; each variant must have observations."""
    if n1 <= 0 or n2 <= 0:
        raise ValueError("Both experiment variants must contain at least one observation.")
    p1, p2 = rate(x1, n1), rate(x2, n2)
    pooled = rate(x1 + x2, n1 + n2)
    se = math.sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2))
    z = (p2 - p1) / se if se else 0.0
    p_value = 2 * (1 - NormalDist().cdf(abs(z)))
    se_diff = math.sqrt(p1 * (1-p1) / n1 + p2 * (1-p2) / n2)
    diff = p2 - p1
    return {
        "control_rate": p1, "treatment_rate": p2, "absolute_uplift": diff,
        "relative_uplift": diff / p1 if p1 else None, "z_score": z, "p_value": p_value,
        "ci95_low": diff - 1.96 * se_diff, "ci95_high": diff + 1.96 * se_diff,
        "significant_at_005": p_value < 0.05,
    }


def summarize(rows):
    variants = {}
    for variant in ("control", "treatment"):
        group = [r for r in rows if r["variant"] == variant]
        activated = sum(r["activated_7d"] for r in group)
        retained = sum(r["retained_d14"] for r in group)
        ttv = [float(r["time_to_value_hours"]) for r in group if r["time_to_value_hours"]]
        support = sum(r["support_contacted"] for r in group)
        variants[variant] = {
            "signups": len(group),
            "email_verified": sum(r["email_verified"] for r in group),
            "first_project_created": sum(r["first_project_created"] for r in group),
            "teammate_invited": sum(r["teammate_invited"] for r in group),
            "activated_7d": activated, "activation_rate": rate(activated, len(group)),
            "retained_d14": retained, "retention_rate": rate(retained, len(group)),
            "median_time_to_value_hours": median(ttv),
            "support_contact_rate": rate(support, len(group)),
        }

    def breakdown(key):
        groups = defaultdict(list)
        for row in rows:
            groups[row[key]].append(row)
        out = []
        for name, group in sorted(groups.items()):
            c = [r for r in group if r["variant"] == "control"]
            t = [r for r in group if r["variant"] == "treatment"]
            cr = rate(sum(r["activated_7d"] for r in c), len(c))
            tr = rate(sum(r["activated_7d"] for r in t), len(t))
            out.append({
                "name": name, "control_n": len(c), "control_rate": cr,
                "treatment_n": len(t), "treatment_rate": tr, "uplift": tr - cr,
            })
        return out

    c, t = variants["control"], variants["treatment"]
    funnel = []
    for key, label in (
        ("email_verified", "Email verified"),
        ("first_project_created", "First project created"),
        ("teammate_invited", "Teammate invited"),
        ("activated_7d", "First shared workflow"),
    ):
        funnel.append({
            "step": label, "control": c[key], "treatment": t[key],
            "control_rate": rate(c[key], c["signups"]),
            "treatment_rate": rate(t[key], t["signups"]),
        })
    return {
        "evidence_type": "synthetic_portfolio_simulation",
        "generated_from": "data/experiment_users.csv",
        "definition": "Activated within 7 days: project created, teammate invited, and shared action completed.",
        "variants": variants,
        "experiment": test_proportions(c["activated_7d"], c["signups"],
                                       t["activated_7d"], t["signups"]),
        "funnel": funnel, "segments": breakdown("segment"),
        "channels": breakdown("acquisition_channel"), "total_workspaces": len(rows),
    }


def main():
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    fields = ("email_verified", "first_project_created", "teammate_invited",
              "shared_action_completed", "activated_7d", "retained_d14", "support_contacted")
    for row in rows:
        for field in fields:
            row[field] = int(row[field])
    metrics = summarize(rows)
    OUT.write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")
    x = metrics["experiment"]
    print(f"Workspaces: {metrics['total_workspaces']:,}")
    print(f"Control activation: {x['control_rate']:.1%}")
    print(f"Treatment activation: {x['treatment_rate']:.1%}")
    print(f"Absolute uplift: {x['absolute_uplift'] * 100:.2f} pp")
    print(f"Relative uplift: {x['relative_uplift']:.1%}")
    print(f"Two-sided p-value: {x['p_value']:.4f}")
    print(f"95% interval: [{x['ci95_low'] * 100:.2f}, {x['ci95_high'] * 100:.2f}] pp")
    print("Significant at 0.05:", x["significant_at_005"])
    print(f"Dashboard metrics written to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
