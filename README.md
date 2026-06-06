# FIFA World Cup Analytics

A portfolio data analytics project that explores the history of the FIFA Men's World Cup using Python, SQL, SQLite and data visualization.

The project demonstrates a practical end-to-end analytics workflow: data collection, data quality checks, cleaning, transformation, metric calculation, SQL reporting, visualization and clear business-style insights.

## Project Goals

The goal of this project is to analyze historical World Cup data and answer questions such as:

- Which countries won the most World Cup titles?
- Which teams achieved the highest number of wins and goals?
- How did tournament size and scoring trends change over time?
- Did host countries perform better than other teams?
- Which matches were the highest scoring?
- How can raw CSV files be transformed into clean BI/reporting datasets?

## Technologies Used

- **Python** — data processing and analysis
- **Pandas** — data cleaning, joins, aggregations and transformations
- **Matplotlib** — data visualization
- **SQLite** — local analytical database
- **SQL** — reusable reporting queries
- **Pytest** — validation tests for the SQLite/export layer
- **Git & GitHub** — version control and portfolio publishing
- **CSV datasets** — raw and processed analytical data

## What I Did Technically

In this project I built a complete small analytics pipeline:

1. Downloaded raw FIFA World Cup datasets from an open-source GitHub data source.
2. Loaded multiple CSV files into Python using Pandas.
3. Inspected dataset structure, columns, missing values and data types.
4. Filtered the data to focus on men's FIFA World Cup tournaments.
5. Cleaned and standardized team/country names for historical consistency.
6. Created processed analytical tables for tournaments, matches, teams, goals, cards and penalty shootouts.
7. Calculated key metrics including titles, wins, goals, average goals per match, host-country performance and penalty shootout statistics.
8. Built visual charts to communicate trends and top-performing teams.
9. Exported cleaned/processed datasets into a local SQLite database.
10. Wrote reusable SQL queries for BI-style reporting outputs.
11. Generated report files and CSV outputs for analysis results.
12. Added automated tests to validate the SQLite export and query outputs.
13. Organized the project with a clean GitHub portfolio structure.

## Dataset Source

This project uses the open-source [`jfjelstul/worldcup`](https://github.com/jfjelstul/worldcup) dataset.

Main input files:

- `tournaments.csv` — tournament metadata
- `matches.csv` — match-level data
- `goals.csv` — goal events
- `bookings.csv` — yellow/red card events
- `penalty_kicks.csv` — penalty shootout data
- `teams.csv` — team and confederation information

## Project Structure

```text
world-cup-analytics/
├── data/
│   ├── raw/                  # original downloaded CSV files
│   └── processed/            # cleaned analytical datasets
├── database/
│   └── worldcup.sqlite       # local SQLite analytical database
├── reports/
│   ├── figures/              # generated PNG charts
│   ├── sql_results/          # SQL query outputs as CSV
│   ├── SUMMARY.md            # main analysis summary
│   ├── SQL_REPORT.md         # SQL / SQLite report
│   └── data_quality_report.md
├── sql_queries/              # reusable SQL queries
├── src/
│   ├── download_data.py      # downloads raw source data
│   ├── analyze_worldcup.py   # cleans data, calculates metrics, creates charts
│   ├── build_sqlite_db.py    # builds SQLite database and SQL outputs
│   └── utils.py              # shared helper functions
├── tests/
│   └── test_sqlite_export.py # pytest validation tests
├── requirements.txt
├── PROJECT_EXPLAINED_RU.md
├── LEARNING_GUIDE_RU.md
└── README.md
```

## How to Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python src/download_data.py
python src/analyze_worldcup.py
python src/build_sqlite_db.py
python -m pytest tests/ -q
```

After running the pipeline, the project generates:

- cleaned CSV files in `data/processed/`
- SQLite database in `database/worldcup.sqlite`
- reusable SQL queries in `sql_queries/`
- SQL output tables in `reports/sql_results/`
- visual charts in `reports/figures/`
- markdown reports in `reports/`

## Key Metrics and Outputs

The project calculates and visualizes:

- number of tournaments, matches and goals
- average goals per match by year
- World Cup winners and title counts
- top teams by wins
- top teams by goals
- highest-scoring matches
- host country performance
- cards by tournament
- penalty shootout conversion statistics
- BI-ready reporting tables in SQLite and CSV format

## Example Business / BI Value

Although the dataset is sports-related, the workflow mirrors real BI and analytics work:

- raw data ingestion
- data validation and cleaning
- metric definition
- analytical table creation
- SQL reporting layer
- visual storytelling
- documentation for business users and technical reviewers

The same approach can be applied to sales, operations, customer behavior, finance or enterprise reporting datasets.

## Skills Demonstrated

- Data cleaning and transformation with Pandas
- Exploratory Data Analysis (EDA)
- KPI / metric design
- Data visualization
- SQL querying and reporting
- SQLite database creation
- Reproducible project structure
- Automated testing with Pytest
- GitHub portfolio documentation

## Summary Insight

World Cup tournaments have grown significantly over time in number of teams and matches. A small group of countries historically dominates title counts and match wins, while host-country advantage exists but does not guarantee tournament success.

## Author

**Yaakov Kris**  
BI Developer | Data Analytics | Power BI | SQL | Python
