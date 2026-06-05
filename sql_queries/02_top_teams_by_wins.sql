SELECT team, matches, wins, draws, losses, goals_for, goals_against, goal_difference, win_rate
FROM team_summary
ORDER BY wins DESC, goal_difference DESC, goals_for DESC
LIMIT 15;
