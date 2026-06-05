import sqlite3
from pathlib import Path

import pandas as pd

from src.build_sqlite_db import export_processed_csvs_to_sqlite, run_named_queries


def test_exports_processed_csv_files_to_sqlite_tables(tmp_path: Path):
    processed_dir = tmp_path / "processed"
    processed_dir.mkdir()
    db_path = tmp_path / "worldcup.sqlite"

    pd.DataFrame({"winner": ["Brazil", "Germany"], "titles": [5, 4]}).to_csv(
        processed_dir / "winners_titles.csv", index=False
    )
    pd.DataFrame({"team": ["Brazil", "Germany"], "wins": [79, 68]}).to_csv(
        processed_dir / "team_summary.csv", index=False
    )

    exported = export_processed_csvs_to_sqlite(processed_dir, db_path)

    assert exported == {"winners_titles": 2, "team_summary": 2}
    with sqlite3.connect(db_path) as conn:
        tables = pd.read_sql_query(
            "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name", conn
        )["name"].tolist()
        assert tables == ["team_summary", "winners_titles"]
        winners = pd.read_sql_query(
            "SELECT winner, titles FROM winners_titles ORDER BY titles DESC", conn
        )
        assert winners.to_dict("records") == [
            {"winner": "Brazil", "titles": 5},
            {"winner": "Germany", "titles": 4},
        ]


def test_runs_named_sql_queries_and_saves_result_csvs(tmp_path: Path):
    db_path = tmp_path / "worldcup.sqlite"
    output_dir = tmp_path / "sql_results"

    with sqlite3.connect(db_path) as conn:
        pd.DataFrame({"winner": ["Brazil", "Germany"], "titles": [5, 4]}).to_sql(
            "winners_titles", conn, index=False
        )

    queries = {
        "top_winners": "SELECT winner, titles FROM winners_titles ORDER BY titles DESC LIMIT 1"
    }

    results = run_named_queries(db_path, queries, output_dir)

    assert list(results) == ["top_winners"]
    assert results["top_winners"].to_dict("records") == [{"winner": "Brazil", "titles": 5}]
    saved = pd.read_csv(output_dir / "top_winners.csv")
    assert saved.to_dict("records") == [{"winner": "Brazil", "titles": 5}]
