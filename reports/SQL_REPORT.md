# SQLite + SQL Report

## Database created

- SQLite file: `database/worldcup.sqlite`
- SQL query files: `sql_queries/`
- SQL result CSVs: `reports/sql_results/`

## Tables exported

- `cards_by_year`: 14 rows
- `clean_matches`: 964 rows
- `clean_tournaments`: 22 rows
- `highest_scoring_matches`: 15 rows
- `host_performance`: 21 rows
- `penalty_shootouts_by_year`: 11 rows
- `team_summary`: 84 rows
- `tournament_metrics_by_year`: 22 rows
- `winners_titles`: 8 rows

## SQL queries included

- `01_top_world_cup_winners.sql` → 8 result rows
- `02_top_teams_by_wins.sql` → 15 result rows
- `03_goals_by_tournament.sql` → 22 result rows
- `04_highest_scoring_matches.sql` → 15 result rows
- `05_host_country_performance.sql` → 21 result rows
- `06_cards_by_tournament.sql` → 14 result rows
- `07_penalty_shootout_conversion.sql` → 11 result rows

## Why this matters for BI/Data Engineering

This step turns the project from simple pandas analysis into a small analytics pipeline:

1. Raw CSV files are downloaded.
2. Python cleans and prepares analytical tables.
3. Processed tables are loaded into SQLite.
4. Reusable SQL queries generate reporting datasets.
5. The project now demonstrates Python + SQL + reproducible analytics workflow.