SELECT year, host_country, host_won, host_matches, host_wins, host_goals_for, host_goals_against,
ROUND(1.0 * host_wins / NULLIF(host_matches, 0), 3) AS host_win_rate
FROM host_performance
ORDER BY year;
