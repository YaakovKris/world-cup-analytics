# FIFA World Cup Analytics — Summary

## Executive summary

- Tournaments analyzed: **22**
- Matches analyzed: **964**
- Goals by official scores: **2,720**
- Goal event rows: **2,720**
- Average goals per match: **2.82**
- Most titles: **Brazil** with **5** titles
- Most match wins: **Brazil** with **79** wins
- Highest-scoring match in the dataset: **Austria vs Switzerland (7–5)**, 12 goals
- Host countries won the tournament **6** times out of **22** tournaments

## Key charts

![Average goals per match](figures/avg_goals_per_match_by_year.png)
![Most titles](figures/most_titles.png)
![Top teams by wins](figures/top_teams_by_wins.png)
![Teams by year](figures/teams_by_year.png)

## Main insights

1. Early World Cups had much more volatile goal averages; later tournaments became more stable and tactically balanced.
2. The tournament expanded strongly over time: more teams produced more matches and a broader global footprint.
3. Titles are highly concentrated among a small number of historically elite football nations.
4. Host advantage exists, but it is not enough by itself: most hosts did not win the tournament.
5. A good GitHub analytics project should show not only charts, but also data quality checks and reproducible code.

## Files generated

- `data/processed/tournament_metrics_by_year.csv`
- `data/processed/team_summary.csv`
- `data/processed/winners_titles.csv`
- `data/processed/highest_scoring_matches.csv`
- `reports/data_quality_report.md`
- `reports/figures/*.png`