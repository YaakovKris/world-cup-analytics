import sqlite3
from pathlib import Path

import pandas as pd

try:
    from src.utils import PROCESSED_DIR, PROJECT_ROOT, REPORTS_DIR, ensure_dirs
except ModuleNotFoundError:  # Allows running as: python src/build_sqlite_db.py
    from utils import PROCESSED_DIR, PROJECT_ROOT, REPORTS_DIR, ensure_dirs

DATABASE_DIR = PROJECT_ROOT / "database"
DATABASE_PATH = DATABASE_DIR / "worldcup.sqlite"
SQL_RESULTS_DIR = REPORTS_DIR / "sql_results"
SQL_QUERIES_DIR = PROJECT_ROOT / "sql_queries"

CSV_TO_TABLES = {
    "clean_tournaments.csv": "clean_tournaments",
    "clean_matches.csv": "clean_matches",
    "tournament_metrics_by_year.csv": "tournament_metrics_by_year",
    "winners_titles.csv": "winners_titles",
    "team_summary.csv": "team_summary",
    "highest_scoring_matches.csv": "highest_scoring_matches",
    "host_performance.csv": "host_performance",
    "cards_by_year.csv": "cards_by_year",
    "penalty_shootouts_by_year.csv": "penalty_shootouts_by_year",
}

SQL_QUERIES = {
    "01_top_world_cup_winners": """
        SELECT winner, titles
        FROM winners_titles
        ORDER BY titles DESC, winner
        LIMIT 10;
    """,
    "02_top_teams_by_wins": """
        SELECT team, matches, wins, draws, losses, goals_for, goals_against, goal_difference, win_rate
        FROM team_summary
        ORDER BY wins DESC, goal_difference DESC, goals_for DESC
        LIMIT 15;
    """,
    "03_goals_by_tournament": """
        SELECT year, host_country, winner, matches, goals, avg_goals_per_match, count_teams
        FROM tournament_metrics_by_year
        ORDER BY year;
    """,
    "04_highest_scoring_matches": """
        SELECT year, match_name, stage_name, score, total_goals, stadium_name, city_name
        FROM highest_scoring_matches
        ORDER BY total_goals DESC, year
        LIMIT 15;
    """,
    "05_host_country_performance": """
        SELECT year, host_country, host_won, host_matches, host_wins, host_goals_for, host_goals_against,
               ROUND(1.0 * host_wins / NULLIF(host_matches, 0), 3) AS host_win_rate
        FROM host_performance
        ORDER BY year;
    """,
    "06_cards_by_tournament": """
        SELECT year, yellow_cards, red_cards, second_yellow_cards, sending_offs
        FROM cards_by_year
        ORDER BY year;
    """,
    "07_penalty_shootout_conversion": """
        SELECT year, penalty_kicks, converted, conversion_rate
        FROM penalty_shootouts_by_year
        ORDER BY year;
    """,
}


def export_processed_csvs_to_sqlite(
    processed_dir: Path = PROCESSED_DIR,
    db_path: Path = DATABASE_PATH,
    csv_to_tables: dict[str, str] | None = None,
) -> dict[str, int]:
    """Export processed CSV files to SQLite tables and return row counts by table."""
    csv_to_tables = csv_to_tables or CSV_TO_TABLES
    db_path.parent.mkdir(parents=True, exist_ok=True)

    exported: dict[str, int] = {}
    with sqlite3.connect(db_path) as conn:
        for csv_name, table_name in csv_to_tables.items():
            csv_path = processed_dir / csv_name
            if not csv_path.exists():
                continue
            df = pd.read_csv(csv_path)
            df.to_sql(table_name, conn, if_exists="replace", index=False)
            exported[table_name] = len(df)
    return exported


def run_named_queries(
    db_path: Path = DATABASE_PATH,
    queries: dict[str, str] | None = None,
    output_dir: Path = SQL_RESULTS_DIR,
) -> dict[str, pd.DataFrame]:
    """Run SQL queries against SQLite and save each result to CSV."""
    queries = queries or SQL_QUERIES
    output_dir.mkdir(parents=True, exist_ok=True)

    results: dict[str, pd.DataFrame] = {}
    with sqlite3.connect(db_path) as conn:
        for query_name, sql in queries.items():
            result = pd.read_sql_query(sql, conn)
            result.to_csv(output_dir / f"{query_name}.csv", index=False)
            results[query_name] = result
    return results


def write_sql_files(queries: dict[str, str] | None = None, sql_dir: Path = SQL_QUERIES_DIR) -> None:
    """Save reusable SQL query files for portfolio readability."""
    queries = queries or SQL_QUERIES
    sql_dir.mkdir(parents=True, exist_ok=True)
    for query_name, sql in queries.items():
        cleaned_sql = "\n".join(line.strip() for line in sql.strip().splitlines())
        (sql_dir / f"{query_name}.sql").write_text(cleaned_sql + "\n", encoding="utf-8")


def write_database_report(exported: dict[str, int], query_results: dict[str, pd.DataFrame]) -> None:
    lines = [
        "# SQLite + SQL Report",
        "",
        "## Database created",
        "",
        f"- SQLite file: `{DATABASE_PATH.relative_to(PROJECT_ROOT)}`",
        f"- SQL query files: `{SQL_QUERIES_DIR.relative_to(PROJECT_ROOT)}/`",
        f"- SQL result CSVs: `{SQL_RESULTS_DIR.relative_to(PROJECT_ROOT)}/`",
        "",
        "## Tables exported",
        "",
    ]

    for table_name, row_count in sorted(exported.items()):
        lines.append(f"- `{table_name}`: {row_count:,} rows")

    lines.extend([
        "",
        "## SQL queries included",
        "",
    ])

    for query_name, result in query_results.items():
        lines.append(f"- `{query_name}.sql` → {len(result):,} result rows")

    lines.extend([
        "",
        "## Why this matters for BI/Data Engineering",
        "",
        "This step turns the project from simple pandas analysis into a small analytics pipeline:",
        "",
        "1. Raw CSV files are downloaded.",
        "2. Python cleans and prepares analytical tables.",
        "3. Processed tables are loaded into SQLite.",
        "4. Reusable SQL queries generate reporting datasets.",
        "5. The project now demonstrates Python + SQL + reproducible analytics workflow.",
    ])

    (REPORTS_DIR / "SQL_REPORT.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    ensure_dirs()
    exported = export_processed_csvs_to_sqlite()
    write_sql_files()
    query_results = run_named_queries()
    write_database_report(exported, query_results)

    print(f"SQLite database created: {DATABASE_PATH}")
    print("Tables exported:")
    for table_name, row_count in sorted(exported.items()):
        print(f"- {table_name}: {row_count:,} rows")
    print(f"SQL result files: {SQL_RESULTS_DIR}")


if __name__ == "__main__":
    main()
