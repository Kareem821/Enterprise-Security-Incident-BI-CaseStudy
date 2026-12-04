# Enterprise Security Incident BI Case Study (Anonymized)

> **Confidentiality Notice:** This repository uses **100% synthetic data** (`data/synthetic_incidents.csv`) generated via Python to demonstrate the data consolidation, KPI design, and root-cause reporting architecture without exposing any proprietary client records.

---

## Dashboard Preview
![Enterprise Security Incident BI Dashboard](screenshots/incident_dashboard_original.png)

## Business Problem
Regional operations teams often track facility security and safety incidents in disconnected regional Excel exports with inconsistent column schemas and date formats, making executive visibility across regions slow and error-prone.

## Analytical Workflow
1. **Multi-Region Consolidation:** Standardized 8 separate regional exports into a unified tabular schema (`incident_id`, `report_date`, `region`, `facility_type`, `site_code`, `fault_category`, `priority`, `status`, `resolution_hours`).
2. **KPI & SLA Tracking:**
   - Overall Incident Volume & Monthly Trend
   - Closure Rate (`~97.7%` Closed vs. `~2.3%` In Progress)
   - Incident Distribution by Facility Type (`Technical Site`, `Admin Building`, `Retail Outlet`, `Data Center`)
   - Pareto Root-Cause Breakdown highlighting top recurring hardware/maintenance faults (`Lighting Outage`, `CCTV Camera Fault`)
3. **Interactive Slicing:** Region, Facility Type, Priority, and Month slicers enabling instant drill-down for operational leads.

---

## Reproducing the Synthetic Dataset
```bash
python scripts/generate_and_analyze.py
```
This regenerates `data/synthetic_incidents.csv` (`10,000` records) and prints summary closure and fault-category metrics.
