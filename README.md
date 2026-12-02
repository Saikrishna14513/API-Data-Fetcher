# API Data Fetcher

A small Python project that pulls data from a public REST API and turns it into analysis-ready files. It fetches **posts** and **users** from the [JSONPlaceholder](https://jsonplaceholder.typicode.com) demo API, saves the raw JSON responses, converts them to flat CSVs with pandas, and prints a short summary of each dataset.

Built as a building block for data-analyst work: the same fetch → save raw → flatten → summarise pattern is what production ETL jobs do at larger scale.

## What It Does

1. **Fetch** — GET requests to `https://jsonplaceholder.typicode.com/posts` and `/users` (with timeout and HTTP error handling).
2. **Save raw** — the untouched JSON responses land in `data/raw/`.
3. **Process** — `pandas.json_normalize` flattens nested fields (e.g. `address.city`, `company.name`) into columns; CSVs land in `data/processed/`.
4. **Summarise** — prints row/column counts and a top-5 breakdown per dataset.

## Setup

```bash
pip install -r requirements.txt
```

Requires Python 3.9+ and an internet connection.

## Usage

```bash
python api_fetcher.py
```

## Example Output

```text
Fetching https://jsonplaceholder.typicode.com/posts ...
Saved data/raw/posts.json and data/processed/posts.csv

--- posts ---
Rows: 100 | Columns: 4
Columns: userId, id, title, body
Posts per user (top 5):
userId
1    10
...

Fetching https://jsonplaceholder.typicode.com/users ...
Saved data/raw/users.json and data/processed/users.csv

--- users ---
Rows: 10 | Columns: 12
Columns: id, name, username, email, address.street, ...
Users per company (top 5):
...
```

## Project Structure

```text
api-data-fetcher/
├── api_fetcher.py      # fetch, save, convert, summarise
├── requirements.txt    # requests, pandas
├── data/
│   ├── raw/            # raw JSON responses (generated, git-ignored)
│   └── processed/      # flattened CSVs (generated, git-ignored)
└── README.md
```

## Author

**Saikrishna Oruganti** — Data Analyst · [LinkedIn](https://www.linkedin.com/in/saikrishnaoruganti) · [Portfolio](https://saikrishna14513.github.io)
