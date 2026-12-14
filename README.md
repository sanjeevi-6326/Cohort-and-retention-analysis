# Cohort and Retention Analysis

![Heatmap](cohort_heatmap.png)

A cohort is the group of customers whose first order was in the same month. Retention is the share of that group who ordered again in a later month.

## Files
`build_db.py` (sample data), `cohort.sql` (query), `cohort.py` (table and heatmap), `retention_table.csv`.

Run: `python build_db.py && python cohort.py`

## What it shows
- Weighted across cohorts, 55% return in month 1, 49% in month 2, 34% in month 3 and 12% in month 6.
- The biggest overall fall happens in the first month.
- Cohorts differ widely: month 1 ranges from 36% (June) to 77% (March).
- Cohorts are small (11 to 20 customers), so one customer changes a figure by 5 to 9 points.

## Choices
CTEs separate the first-order month from later activity. Each customer is counted once per month. A heatmap makes the drop easy to see.

## Limitation
The data is randomly generated with a built-in decline, so this shows the method, not real customer behaviour. Later cohorts have fewer months of history.

## Suggested action (for real data)
Follow up with new customers within 30 days, then measure whether month 1 retention improves.

## What I would do differently next time
Use real data with several years and larger cohorts.
