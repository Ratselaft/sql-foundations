#!/usr/bin/env bash
# setup_mac.sh
# Setup day for the Data Engineering Learning Plan (sql-foundations).
# Run it from inside this folder:   bash setup_mac.sh
#
# What I do here, in order:
#   1. Check the tools I need (Python 3.11, Git, Docker or Colima).
#   2. Create a Python 3.11 virtual environment and install the libraries.
#   3. Create the .env file for Postgres from the example.
#   4. Download the 2024 NYC yellow taxi files (asks you first).
#   5. Start Postgres in Docker.
#   6. Create a local Git repository (no push).
#   7. Run the setup-day success checks.
#
# I never install Docker Desktop for you, because it needs your admin password.
# I only print what to do.

set -euo pipefail

# I move into the folder this script lives in, so relative paths always work.
cd "$(dirname "$0")"

echo "== Step 1: checking tools =="

# I look for Python 3.11 first, because the plan is written for 3.11.
if command -v python3.11 >/dev/null 2>&1; then
    python_command="python3.11"
    echo "Found $(python3.11 --version)"
else
    echo "Python 3.11 is not installed."
    if command -v brew >/dev/null 2>&1; then
        read -r -p "Install it now with Homebrew (brew install python@3.11)? [y/N] " install_answer
        if [[ "$install_answer" =~ ^[Yy]$ ]]; then
            brew install python@3.11
            python_command="python3.11"
        else
            echo "Stopping here. Install Python 3.11, then run this script again."
            exit 1
        fi
    else
        echo "Homebrew is not installed either. Install Python 3.11 from https://www.python.org/downloads/ and run this script again."
        exit 1
    fi
fi

# I check Git, because every week ends with a push.
if command -v git >/dev/null 2>&1; then
    echo "Found $(git --version)"
else
    echo "Git is missing. Run: xcode-select --install   then run this script again."
    exit 1
fi

# I check for a working Docker engine. Docker Desktop or Colima both work.
docker_ready="no"
if command -v docker >/dev/null 2>&1; then
    if docker info >/dev/null 2>&1; then
        docker_ready="yes"
        echo "Docker is installed and running."
    else
        echo "Docker is installed but the engine is not running."
        echo "Start Docker Desktop, or run: colima start"
    fi
else
    echo "Docker is not installed. Install Docker Desktop from https://www.docker.com/products/docker-desktop/"
    echo "or use Colima: brew install colima docker docker-compose && colima start"
fi

echo
echo "== Step 2: Python environment =="

# I create the virtual environment only if it does not exist yet,
# so running this script twice is safe.
if [ ! -d ".venv" ]; then
    "$python_command" -m venv .venv
    echo "Created .venv"
else
    echo ".venv already exists, keeping it."
fi

# I install the libraries into the virtual environment, not into system Python.
./.venv/bin/python -m pip install --upgrade pip --quiet
./.venv/bin/python -m pip install -r requirements.txt --quiet
echo "Libraries installed: $(./.venv/bin/python -m pip list 2>/dev/null | grep -Ei '^(duckdb|pandas|polars|pyarrow|psycopg) ' | awk '{print $1" "$2}' | tr '\n' ' ')"

echo
echo "== Step 3: Postgres settings =="

# I copy the example settings once. The real .env stays out of Git.
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "Created .env from .env.example. Change POSTGRES_PASSWORD in .env if you like."
else
    echo ".env already exists, keeping it."
fi

echo
echo "== Step 4: taxi data =="

# I ask before downloading, because the files take up disk space.
read -r -p "Download the 12 monthly 2024 yellow taxi files now? [y/N] " download_answer
if [[ "$download_answer" =~ ^[Yy]$ ]]; then
    ./.venv/bin/python download_data.py
else
    echo "Skipped. Run later with: ./.venv/bin/python download_data.py"
fi

echo
echo "== Step 5: Postgres in Docker =="

# I only start Postgres when the Docker engine is actually running.
if [ "$docker_ready" = "yes" ]; then
    docker compose up -d
    echo "Postgres is starting on port 5432."
else
    echo "Skipped, because Docker is not running yet. When it is, run: docker compose up -d"
fi

echo
echo "== Step 6: local Git repository =="

# I create a local repository only. Nothing is pushed to GitHub from here;
# you create the GitHub repo and push when you are ready.
if [ ! -d ".git" ]; then
    git init --quiet
    git branch -M main
    echo "Created a local Git repository on branch main."
else
    echo "Git repository already exists, keeping it."
fi

echo
echo "== Step 7: success checks =="

# I finish by running the same checks the plan asks for on setup day.
./.venv/bin/python check_setup.py
