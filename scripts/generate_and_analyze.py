"""
Generate a 100% synthetic, anonymized multi-region security incident dataset (10,000 rows)
and compute operational KPIs for the Enterprise Security Incident BI Case Study.
No real client data, logos, or site identifiers are used.
"""

import csv
import random
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

REGIONS = [
    ("Region-Central", 0.24),
    ("Region-East", 0.18),
    ("Region-West", 0.16),
    ("Region-North", 0.12),
    ("Region-South", 0.10),
    ("Region-Coastal", 0.08),
    ("Region-Highlands", 0.07),
    ("Region-Border", 0.05),
]

FACILITY_TYPES = [
    ("Technical Site", 0.70),
    ("Admin Building", 0.26),
    ("Retail Outlet", 0.03),
    ("Data Center", 0.01),
]

FAULT_CATEGORIES = [
    ("Lighting Outage", 0.30),
    ("CCTV Camera Fault", 0.29),
    ("Gate / Access Control", 0.08),
    ("Water Leak / HVAC", 0.07),
    ("Power / Generator Alert", 0.06),
    ("Fire Alarm Trouble", 0.05),
    ("Perimeter / Fence Issue", 0.05),
    ("Routine Safety Observation", 0.10),
]

PRIORITIES = [("Critical", 0.12), ("High", 0.28), ("Medium", 0.42), ("Low", 0.18)]


def weighted_choice(options):
    items, weights = zip(*options)
    return random.choices(items, weights=weights, k=1)[0]


def main():
    out_dir = Path(__file__).resolve().parent.parent / "data"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_csv = out_dir / "synthetic_incidents.csv"

    start_date = datetime(2025, 1, 1)
    rows = []
    for i in range(1, 10001):
        region = weighted_choice(REGIONS)
        facility = weighted_choice(FACILITY_TYPES)
        fault = weighted_choice(FAULT_CATEGORIES)
        priority = weighted_choice(PRIORITIES)
        created_at = start_date + timedelta(days=random.randint(0, 364), hours=random.randint(0, 23))
        status = "Closed" if random.random() < 0.977 else "In Progress"
        resolution_hours = random.randint(2, 72) if status == "Closed" else ""

        rows.append([
            f"INC-{100000 + i}",
            created_at.strftime("%Y-%m-%d"),
            created_at.strftime("%Y-%m"),
            region,
            facility,
            f"Site-{region.split('-')[1][:3].upper()}-{random.randint(101, 145)}",
            fault,
            priority,
            status,
            resolution_hours,
        ])

    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "incident_id", "report_date", "report_month", "region",
            "facility_type", "site_code", "fault_category",
            "priority", "status", "resolution_hours"
        ])
        writer.writerows(rows)

    status_counts = Counter(r[8] for r in rows)
    fault_counts = Counter(r[6] for r in rows)
    print(f"Generated {len(rows)} synthetic rows -> {out_csv}")
    print(f"Closure Rate: {status_counts['Closed'] / len(rows) * 100:.2f}%")
    print("Top 3 Fault Categories:", fault_counts.most_common(3))


if __name__ == "__main__":
    main()
