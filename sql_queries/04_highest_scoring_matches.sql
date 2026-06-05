SELECT year, match_name, stage_name, score, total_goals, stadium_name, city_name
FROM highest_scoring_matches
ORDER BY total_goals DESC, year
LIMIT 15;
