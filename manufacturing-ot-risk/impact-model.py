"""Hypothetical lost gross contribution at varying production shutdown durations."""
from pathlib import Path
import csv
# Fictional example. Gross contribution, not sales revenue or total loss.
units_per_hour = 1200
contribution_per_unit = 0.30
rows = [(h, units_per_hour*h, round(units_per_hour*h*contribution_per_unit,2))
        for h in (1, 4, 8, 24)]
assert rows[2] == (8, 9600, 2880.0)
with Path(__file__).with_name("impact-scenarios.csv").open("w",newline="") as f:
    writer=csv.writer(f)
    writer.writerow(["downtime_hours","units_not_produced","illustrative_lost_contribution_gbp"])
    writer.writerows(rows)
print("Four illustrative downtime scenarios generated.")
