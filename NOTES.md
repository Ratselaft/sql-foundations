# Notes

## Week 1: window functions

| Query | What it answers | Median time (3 runs) |
| --- | --- | --- |
| 1 | Daily fares and running total | |
| 2 | Zone revenue rank per day | |
| 3 | Minutes between pickups per zone (LAG) | |
| 4 | 7-day moving average | |
| 5 | Top 3 trips per zone (QUALIFY) | |
| 5b | Top 3 trips per zone, no window function | |

What surprised me:

## Week 2: query plans, OLTP vs OLAP

| Experiment | Before | After |
| --- | --- | --- |
| Zone and day lookup, Postgres, no index vs index | | |

| Query | Postgres median | DuckDB median |
| --- | --- | --- |
| Total revenue by zone | | |
| One trip by ID | | |

Why the column store wins the aggregation:

Why the row store wins the single-row lookup:
