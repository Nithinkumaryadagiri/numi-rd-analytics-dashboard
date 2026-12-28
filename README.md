# R&D Analytics Dashboard

Synthetic-data learning project built to prepare for the Numi internship. Not production or employer work.

## Problem
Aggregated experiment outcomes into comparable KPIs with confidence intervals, helping scientists judge whether a formulation change is real or noise.

## Approach
- Separated batch, operator and instrument effects in breakdowns, preventing misleading averages when experimental conditions differ between runs.
- Designed dashboard tables for fast filtering by study and date, supporting recurring R&D review without manual spreadsheet preparation.

## Architecture
```mermaid
flowchart LR
 A[Synthetic records] --> B[Validation and deduplication]
 B --> C[Grouped analytics]
 C --> D[Summary and flags]
 B --> E[Monitoring: flagged rate]
```

## Run
`python3 main.py` and `python3 -m pytest -q`

## Metrics and monitoring
Accepted count, flagged identifiers, per-group count, total and mean. In production: freshness, flagged rate, latency and drift alerts.
