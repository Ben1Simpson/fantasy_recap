from yfpy.query import YahooFantasySportsQuery
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

from fantasy_recap.utils.best_and_worst_week import best_and_worst_week
from fantasy_recap.utils.closest_game import closest_game
from fantasy_recap.utils.biggest_blowout import biggest_blowout
from fantasy_recap.utils.bench_players_score import bench_players_score
from fantasy_recap.utils.clean_team_name import clean_team_name

# Data for 2024-25 season with friends
league_id="38192"
game_id_2024_25 = 453


# Data for 2025-26 season with friends
league_id_2025_26 = "28489"
game_id_2025_26 = 465

# Data for 2025-26 season with the fam
league_id_2025_26_fam = "119319"
game_id_2025_26_fam = 465


game_code="nhl"


query = YahooFantasySportsQuery(
    league_id=league_id_2025_26,
    game_code=game_code,
    game_id = game_id_2025_26
)


league_info = query.get_league_info()
current_week = league_info.current_week

best_week, worst_week = best_and_worst_week(query, current_week)

closest_matchup = closest_game(query, current_week)

lopsided_matchup = biggest_blowout(query, current_week)

best_bench = bench_players_score(query, current_week)


print("The best team this week was {} with a score of {}.".format(clean_team_name(best_week["team"]), best_week["score"]))
print("The worst team this week was {} with a score of {}.".format(clean_team_name(worst_week["team"]), worst_week["score"]))
print("The closest game was between {} and {} with a margin of {} points.".format(
    clean_team_name(closest_matchup["winning_team"]), clean_team_name(closest_matchup["losing_team"]), closest_matchup["margin"]))
print("The biggest blowout was between {} and {} with a margin of {} points.".format(
    clean_team_name(lopsided_matchup["winning_team"]), clean_team_name(lopsided_matchup["losing_team"]), lopsided_matchup["margin"]))
print("The team with the best bench this week was {} with a bench score of {}.".format(
    clean_team_name(best_bench["team"]), best_bench["bench_score"]))


# query = YahooFantasySportsQuery(
#     league_id=None,
#     game_code="nhl"
# )

# print(query.get_all_yahoo_fantasy_game_keys())