#!/usr/bin/env python3
"""Generate deterministic synthetic Orbit onboarding experiment data."""
import csv
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "experiment_users.csv"
N_PER_ARM = 1200


class LCG:
    def __init__(self, seed):
        self.state = seed

    def random(self):
        self.state = (1664525 * self.state + 1013904223) & 0xFFFFFFFF
        return self.state / 4294967296

    def pick(self, values):
        return values[int(self.random() * len(values))]


def main():
    rng = LCG(20261101)
    segments = ["Solo founder", "Operations lead", "Functional manager"]
    channels = ["Organic", "Paid search", "Referral", "Partner"]
    start = date(2026, 10, 1)
    rows = []
    for variant in ("control", "treatment"):
        for index in range(N_PER_ARM):
            signup_day = int(rng.random() * 56)
            segment = rng.pick(segments)
            channel = rng.pick(channels)
            verified = rng.random() < 0.84
            project = verified and rng.random() < 0.90
            invited = project and rng.random() < (0.70 if variant == "control" else 0.75)
            shared = invited and rng.random() < (0.64 if variant == "control" else 0.70)
            activated = project and invited and shared
            retained = rng.random() < ((0.68 if variant == "control" else 0.69) if activated else 0.17)
            support = rng.random() < (0.16 if variant == "control" else 0.14)
            ttv = round(8 + rng.random() * 112, 1) if activated else ""
            rows.append({
                "workspace_id": f"ws-{variant[0]}-{index + 1:04d}",
                "signup_date": (start + timedelta(days=signup_day)).isoformat(),
                "segment": segment, "acquisition_channel": channel, "variant": variant,
                "email_verified": int(verified), "first_project_created": int(project),
                "teammate_invited": int(invited), "shared_action_completed": int(shared),
                "activated_7d": int(activated), "retained_d14": int(retained),
                "time_to_value_hours": ttv, "support_contacted": int(support),
            })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows):,} synthetic workspaces to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
