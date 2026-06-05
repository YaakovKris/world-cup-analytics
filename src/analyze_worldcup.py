import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

from utils import RAW_DIR, PROCESSED_DIR, REPORTS_DIR, FIGURES_DIR, ensure_dirs

sns.set_theme(style="whitegrid", palette="deep")


def read_csv(name: str) -> pd.DataFrame:
    return pd.read_csv(RAW_DIR / name)


def filter_mens(df: pd.DataFrame) -> pd.DataFrame:
    return df[df["tournament_name"].str.contains("Men's World Cup", regex=False, na=False)].copy()


def normalize_country_name(name: str) -> str:
    """Normalize historical country names for modern analytical summaries.

    Raw data is preserved in clean tables. This function is used only for portfolio-level
    summary charts, so Germany's titles are shown as 4 instead of splitting West Germany
    and Germany.
    """
    mapping = {
        "West Germany": "Germany",
    }
    return mapping.get(name, name)


def save_bar_chart(df: pd.DataFrame, x: str, y: str, title: str, filename: str, xlabel: str = "", ylabel: str = "") -> None:
    plt.figure(figsize=(11, 6))
    ax = sns.barplot(data=df, x=x, y=y, hue=x, legend=False)
    ax.set_title(title, fontsize=15, weight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    for container in ax.containers:
        ax.bar_label(container, fontsize=9)
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / filename, dpi=180)
    plt.close()


def save_line_chart(df: pd.DataFrame, x: str, y: str, title: str, filename: str, xlabel: str = "", ylabel: str = "") -> None:
    plt.figure(figsize=(12, 6))
    ax = sns.lineplot(data=df, x=x, y=y, marker="o", linewidth=2.5)
    ax.set_title(title, fontsize=15, weight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / filename, dpi=180)
    plt.close()


def build_team_match_table(matches: pd.DataFrame) -> pd.DataFrame:
    home = matches[[
        "year", "match_id", "stage_name", "home_team_name", "away_team_name",
        "home_team_score", "away_team_score", "home_team_win", "away_team_win", "draw"
    ]].rename(columns={
        "home_team_name": "team",
        "away_team_name": "opponent",
        "home_team_score": "goals_for",
        "away_team_score": "goals_against",
        "home_team_win": "win",
        "away_team_win": "loss",
    })
    home["side"] = "home"

    away = matches[[
        "year", "match_id", "stage_name", "away_team_name", "home_team_name",
        "away_team_score", "home_team_score", "away_team_win", "home_team_win", "draw"
    ]].rename(columns={
        "away_team_name": "team",
        "home_team_name": "opponent",
        "away_team_score": "goals_for",
        "home_team_score": "goals_against",
        "away_team_win": "win",
        "home_team_win": "loss",
    })
    away["side"] = "away"

    team_matches = pd.concat([home, away], ignore_index=True)
    team_matches["team"] = team_matches["team"].map(normalize_country_name)
    team_matches["opponent"] = team_matches["opponent"].map(normalize_country_name)
    team_matches["points_like"] = team_matches["win"].astype(int) * 3 + team_matches["draw"].astype(int)
    return team_matches


def main() -> None:
    ensure_dirs()

    tournaments = filter_mens(read_csv("tournaments.csv"))
    matches = filter_mens(read_csv("matches.csv"))
    goals = filter_mens(read_csv("goals.csv"))
    bookings = filter_mens(read_csv("bookings.csv"))
    penalties = filter_mens(read_csv("penalty_kicks.csv"))
    teams = read_csv("teams.csv")

    tournaments["year"] = tournaments["year"].astype(int)
    matches["year"] = matches["tournament_id"].str.extract(r"WC-(\d{4})").astype(int)
    goals["year"] = goals["tournament_id"].str.extract(r"WC-(\d{4})").astype(int)
    bookings["year"] = bookings["tournament_id"].str.extract(r"WC-(\d{4})").astype(int)
    penalties["year"] = penalties["tournament_id"].str.extract(r"WC-(\d{4})").astype(int)

    # Clean historical duplicate/replayed rows by keeping the official match_id row only.
    matches = matches.drop_duplicates(subset=["match_id"]).copy()

    # Core metrics
    total_tournaments = tournaments["tournament_id"].nunique()
    total_matches = matches["match_id"].nunique()
    total_goals_by_score = int(matches["home_team_score"].sum() + matches["away_team_score"].sum())
    total_goal_events = int(len(goals))
    avg_goals_per_match = total_goals_by_score / total_matches

    tournaments["winner_normalized"] = tournaments["winner"].map(normalize_country_name)
    winners = tournaments.groupby("winner_normalized", as_index=False).size().rename(columns={"winner_normalized": "winner", "size": "titles"})
    winners = winners.sort_values(["titles", "winner"], ascending=[False, True])

    by_year = matches.groupby("year", as_index=False).agg(
        matches=("match_id", "nunique"),
        goals=("home_team_score", "sum"),
        away_goals=("away_team_score", "sum"),
    )
    by_year["goals"] = by_year["goals"] + by_year["away_goals"]
    by_year = by_year.drop(columns=["away_goals"])
    by_year["avg_goals_per_match"] = (by_year["goals"] / by_year["matches"]).round(2)
    by_year = by_year.merge(tournaments[["year", "host_country", "winner", "count_teams"]], on="year", how="left")

    team_matches = build_team_match_table(matches)
    team_summary = team_matches.groupby("team", as_index=False).agg(
        matches=("match_id", "count"),
        wins=("win", "sum"),
        draws=("draw", "sum"),
        losses=("loss", "sum"),
        goals_for=("goals_for", "sum"),
        goals_against=("goals_against", "sum"),
        points_like=("points_like", "sum"),
    )
    team_summary["goal_difference"] = team_summary["goals_for"] - team_summary["goals_against"]
    team_summary["win_rate"] = (team_summary["wins"] / team_summary["matches"]).round(3)
    team_summary = team_summary.sort_values(["wins", "goal_difference", "goals_for"], ascending=False)

    goals["team_normalized"] = goals["team_name"].map(normalize_country_name)
    top_scorers_by_team = goals.groupby("team_normalized", as_index=False).size().rename(columns={"team_normalized": "team", "size": "goal_events"})
    top_scorers_by_team = top_scorers_by_team.sort_values("goal_events", ascending=False)

    high_scoring_matches = matches.assign(
        total_goals=matches["home_team_score"] + matches["away_team_score"]
    ).sort_values(["total_goals", "year"], ascending=[False, True])[[
        "year", "match_name", "stage_name", "score", "total_goals", "stadium_name", "city_name"
    ]].head(15)

    host_performance_rows = []
    for _, tournament in tournaments.iterrows():
        year = tournament["year"]
        host = tournament["host_country"]
        host_normalized = normalize_country_name(host)
        year_team_matches = team_matches[(team_matches["year"] == year) & (team_matches["team"] == host_normalized)]
        if not year_team_matches.empty:
            host_performance_rows.append({
                "year": year,
                "host_country": host,
                "host_won": int(tournament["host_won"]),
                "host_matches": int(year_team_matches["match_id"].count()),
                "host_wins": int(year_team_matches["win"].sum()),
                "host_goals_for": int(year_team_matches["goals_for"].sum()),
                "host_goals_against": int(year_team_matches["goals_against"].sum()),
            })
    host_performance = pd.DataFrame(host_performance_rows)

    cards_by_year = bookings.groupby("year", as_index=False).agg(
        yellow_cards=("yellow_card", "sum"),
        red_cards=("red_card", "sum"),
        second_yellow_cards=("second_yellow_card", "sum"),
        sending_offs=("sending_off", "sum"),
    )

    penalty_summary = penalties.groupby("year", as_index=False).agg(
        penalty_kicks=("penalty_kick_id", "count"),
        converted=("converted", "sum"),
    )
    penalty_summary["conversion_rate"] = (penalty_summary["converted"] / penalty_summary["penalty_kicks"]).round(3)

    # Data quality checks
    match_score_goals = matches.set_index("match_id").assign(
        score_total=lambda d: d["home_team_score"] + d["away_team_score"]
    )["score_total"]
    goals_per_match = goals.groupby("match_id").size()
    score_vs_events = pd.concat([match_score_goals, goals_per_match.rename("goal_events")], axis=1).fillna(0)
    score_vs_events["difference"] = score_vs_events["score_total"] - score_vs_events["goal_events"]
    mismatches = score_vs_events[score_vs_events["difference"] != 0]

    quality_lines = [
        "# Data Quality Report",
        "",
        f"Raw men's tournaments: {len(tournaments):,}",
        f"Raw men's matches after match_id de-duplication: {len(matches):,}",
        f"Duplicate match_id rows after cleaning: {matches['match_id'].duplicated().sum():,}",
        f"Missing match scores: {matches[['home_team_score', 'away_team_score']].isna().sum().sum():,}",
        f"Goals by match scores: {total_goals_by_score:,}",
        f"Goal event rows: {total_goal_events:,}",
        f"Matches where score total differs from goal events: {len(mismatches):,}",
        "",
        "Note: Historical football data may have small differences between official score totals and event-level goal rows because of source limitations, own-goal attribution, missing scorer records, or historical corrections.",
    ]
    (REPORTS_DIR / "data_quality_report.md").write_text("\n".join(quality_lines), encoding="utf-8")

    # Save processed tables
    tournaments.to_csv(PROCESSED_DIR / "clean_tournaments.csv", index=False)
    matches.to_csv(PROCESSED_DIR / "clean_matches.csv", index=False)
    by_year.to_csv(PROCESSED_DIR / "tournament_metrics_by_year.csv", index=False)
    winners.to_csv(PROCESSED_DIR / "winners_titles.csv", index=False)
    team_summary.to_csv(PROCESSED_DIR / "team_summary.csv", index=False)
    high_scoring_matches.to_csv(PROCESSED_DIR / "highest_scoring_matches.csv", index=False)
    host_performance.to_csv(PROCESSED_DIR / "host_performance.csv", index=False)
    cards_by_year.to_csv(PROCESSED_DIR / "cards_by_year.csv", index=False)
    penalty_summary.to_csv(PROCESSED_DIR / "penalty_shootouts_by_year.csv", index=False)

    # Charts
    save_line_chart(by_year, "year", "avg_goals_per_match", "Average goals per match by World Cup", "avg_goals_per_match_by_year.png", "Year", "Goals per match")
    save_line_chart(by_year, "year", "matches", "Number of matches by World Cup", "matches_by_year.png", "Year", "Matches")
    save_line_chart(by_year, "year", "count_teams", "Tournament expansion: teams by World Cup", "teams_by_year.png", "Year", "Teams")
    save_bar_chart(winners.head(10), "winner", "titles", "Most World Cup titles", "most_titles.png", "Country", "Titles")
    save_bar_chart(team_summary.head(12), "team", "wins", "Top teams by World Cup match wins", "top_teams_by_wins.png", "Team", "Wins")
    save_bar_chart(top_scorers_by_team.head(12), "team", "goal_events", "Top teams by goal events", "top_teams_by_goals.png", "Team", "Goals")

    summary_lines = [
        "# FIFA World Cup Analytics — Summary",
        "",
        "## Executive summary",
        "",
        f"- Tournaments analyzed: **{total_tournaments}**",
        f"- Matches analyzed: **{total_matches:,}**",
        f"- Goals by official scores: **{total_goals_by_score:,}**",
        f"- Goal event rows: **{total_goal_events:,}**",
        f"- Average goals per match: **{avg_goals_per_match:.2f}**",
        f"- Most titles: **{winners.iloc[0]['winner']}** with **{int(winners.iloc[0]['titles'])}** titles",
        f"- Most match wins: **{team_summary.iloc[0]['team']}** with **{int(team_summary.iloc[0]['wins'])}** wins",
        f"- Highest-scoring match in the dataset: **{high_scoring_matches.iloc[0]['match_name']} ({high_scoring_matches.iloc[0]['score']})**, {int(high_scoring_matches.iloc[0]['total_goals'])} goals",
        f"- Host countries won the tournament **{int(tournaments['host_won'].sum())}** times out of **{total_tournaments}** tournaments",
        "",
        "## Key charts",
        "",
        "![Average goals per match](figures/avg_goals_per_match_by_year.png)",
        "![Most titles](figures/most_titles.png)",
        "![Top teams by wins](figures/top_teams_by_wins.png)",
        "![Teams by year](figures/teams_by_year.png)",
        "",
        "## Main insights",
        "",
        "1. Early World Cups had much more volatile goal averages; later tournaments became more stable and tactically balanced.",
        "2. The tournament expanded strongly over time: more teams produced more matches and a broader global footprint.",
        "3. Titles are highly concentrated among a small number of historically elite football nations.",
        "4. Host advantage exists, but it is not enough by itself: most hosts did not win the tournament.",
        "5. A good GitHub analytics project should show not only charts, but also data quality checks and reproducible code.",
        "",
        "## Files generated",
        "",
        "- `data/processed/tournament_metrics_by_year.csv`",
        "- `data/processed/team_summary.csv`",
        "- `data/processed/winners_titles.csv`",
        "- `data/processed/highest_scoring_matches.csv`",
        "- `reports/data_quality_report.md`",
        "- `reports/figures/*.png`",
    ]
    (REPORTS_DIR / "SUMMARY.md").write_text("\n".join(summary_lines), encoding="utf-8")

    print("Analysis complete")
    print(f"Tournaments: {total_tournaments}")
    print(f"Matches: {total_matches}")
    print(f"Goals: {total_goals_by_score}")
    print(f"Average goals per match: {avg_goals_per_match:.2f}")
    print(f"Reports directory: {REPORTS_DIR}")


if __name__ == "__main__":
    main()
