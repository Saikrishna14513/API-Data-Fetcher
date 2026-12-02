"""API Data Fetcher.

Fetches posts and users from the JSONPlaceholder demo API
(https://jsonplaceholder.typicode.com), saves the raw JSON responses to
``data/raw/``, converts them to CSV files in ``data/processed/``, and
prints a short pandas summary of each dataset.

Usage:
    pip install -r requirements.txt
    python api_fetcher.py
"""

import json
from pathlib import Path

import pandas as pd
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
ENDPOINTS = ("posts", "users")
RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
TIMEOUT_SECONDS = 30


def fetch_json(endpoint: str) -> list:
    """Fetch one endpoint and return the decoded JSON list.

    Raises:
        requests.HTTPError: if the API returns an error status.
        requests.RequestException: on network problems.
    """
    url = f"{BASE_URL}/{endpoint}"
    print(f"Fetching {url} ...")
    response = requests.get(url, timeout=TIMEOUT_SECONDS)
    response.raise_for_status()
    return response.json()


def save_raw(endpoint: str, records: list) -> Path:
    """Save the raw JSON response for an endpoint to data/raw/."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    path = RAW_DIR / f"{endpoint}.json"
    path.write_text(json.dumps(records, indent=2), encoding="utf-8")
    return path


def save_csv(endpoint: str, records: list) -> Path:
    """Convert records to a DataFrame and save as CSV in data/processed/.

    Nested fields (e.g. the user address) are flattened to dotted column
    names so the CSV stays analysis-friendly.
    """
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.json_normalize(records)
    path = PROCESSED_DIR / f"{endpoint}.csv"
    df.to_csv(path, index=False)
    return path


def summarise(endpoint: str, records: list) -> None:
    """Print a small pandas summary of a dataset."""
    df = pd.json_normalize(records)
    print(f"\n--- {endpoint} ---")
    print(f"Rows: {len(df)} | Columns: {len(df.columns)}")
    print("Columns:", ", ".join(df.columns))
    if endpoint == "posts":
        print("Posts per user (top 5):")
        print(df["userId"].value_counts().head())
    if endpoint == "users":
        print("Users per company (top 5):")
        print(df["company.name"].value_counts().head())


def main() -> None:
    """Fetch every endpoint, save raw + processed copies, and summarise."""
    for endpoint in ENDPOINTS:
        try:
            records = fetch_json(endpoint)
        except requests.RequestException as exc:
            print(f"ERROR fetching {endpoint}: {exc}")
            continue
        raw_path = save_raw(endpoint, records)
        csv_path = save_csv(endpoint, records)
        print(f"Saved {raw_path} and {csv_path}")
        summarise(endpoint, records)


if __name__ == "__main__":
    main()
