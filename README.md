# sql-foundations

Phase 1 of my 12-week data engineering learning plan: window functions, query plans, and OLTP vs OLAP, measured on the NYC taxi trip data for 2024.

## Quick start (macOS)

```bash
cd sql-foundations
bash setup_mac.sh
```

The script checks Python 3.11, Git and Docker, creates a virtual environment, installs the libraries, downloads the taxi data (after asking), starts Postgres and runs the setup checks.

To rerun only the checks:

```bash
./.venv/bin/python check_setup.py
```

## What is in here

| Path | Purpose |
| --- | --- |
| `setup_mac.sh` | One-command setup |
| `download_data.py` | Downloads the 12 monthly 2024 yellow taxi Parquet files into `data/` |
| `docker-compose.yml` | Postgres 16 for the OLTP experiments |
| `check_setup.py` | Setup-day success checks |
| `queries/` | Week 1 and week 2 SQL |
| `NOTES.md` | What I built, what I measured, what I learned |

## Data source

NYC Taxi and Limousine Commission, [TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page). The data files are not committed to this repo.
