"""
check_setup.py

Runs the setup-day success checks from the learning plan:
  1. DuckDB can count the rows in the January 2024 file.
  2. Postgres is running and I can connect to it.
  3. Git will not commit any data files.

Each check prints PASS or FAIL with the reason, so I know exactly what to fix.
"""

from pathlib import Path
import os
import subprocess

project_folder = Path(__file__).parent
january_file = project_folder / "data" / "yellow_tripdata_2024-01.parquet"


def check_duckdb_count() -> bool:
    """I check that DuckDB can read the January file and count its rows."""
    import duckdb

    if not january_file.exists():
        print("FAIL  DuckDB check: the January file is missing. Run download_data.py first.")
        return False

    # I open an in-memory connection and run the count through it.
    duckdb_connection = duckdb.connect()
    row_count = duckdb_connection.execute(
        f"SELECT count(*) FROM '{january_file}'"
    ).fetchall()[0][0]
    duckdb_connection.close()
    print(f"PASS  DuckDB counted {row_count:,} rows in January 2024.")
    return True


def check_postgres_connection() -> bool:
    """I check that the Postgres container accepts a connection."""
    import psycopg
    from dotenv import load_dotenv

    # I read the connection settings from .env, so no password lives in code.
    load_dotenv(project_folder / ".env")
    connection_settings = {
        "host": os.getenv("POSTGRES_HOST", "localhost"),
        "port": os.getenv("POSTGRES_PORT", "5432"),
        "user": os.getenv("POSTGRES_USER"),
        "password": os.getenv("POSTGRES_PASSWORD"),
        "dbname": os.getenv("POSTGRES_DB"),
    }

    try:
        with psycopg.connect(**connection_settings, connect_timeout=5) as connection:
            server_version = connection.execute("SHOW server_version").fetchone()[0]
        print(f"PASS  Connected to Postgres {server_version}.")
        return True
    except Exception as connection_error:
        print(f"FAIL  Postgres check: {connection_error}")
        print("      Start Docker, then run: docker compose up -d")
        return False


def check_git_ignores_data() -> bool:
    """I check that Git sees no data files, so nothing large gets pushed."""
    git_folder = project_folder / ".git"
    if not git_folder.exists():
        print("FAIL  Git check: this folder is not a Git repository yet. Run: git init")
        return False

    status_output = subprocess.run(
        ["git", "status", "--porcelain", "--untracked-files=all"],
        cwd=project_folder,
        capture_output=True,
        text=True,
    ).stdout

    # I look for any data-type file that Git would pick up.
    data_like_lines = [
        line for line in status_output.splitlines()
        if line.strip().endswith((".parquet", ".csv", ".duckdb", ".env"))
    ]
    if data_like_lines:
        print("FAIL  Git would track these data or secret files:")
        for line in data_like_lines:
            print(f"      {line}")
        return False

    print("PASS  Git ignores the data files and .env.")
    return True


def main() -> None:
    results = [
        check_duckdb_count(),
        check_postgres_connection(),
        check_git_ignores_data(),
    ]
    passed_count = sum(results)
    print(f"\n{passed_count} of {len(results)} setup checks passed.")
    if passed_count == len(results):
        print("Setup day is done. Make your first commit and push, then tick the boxes in the plan.")


if __name__ == "__main__":
    main()
