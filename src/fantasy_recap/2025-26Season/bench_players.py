from yfpy.query import YahooFantasySportsQuery
from dotenv import load_dotenv
import datetime

# Load environment variables from .env
load_dotenv()

# This is the query for the 2024-25 season
query = YahooFantasySportsQuery(
    league_id="38192",
    game_code="nhl",
    game_id = 453
)

# get the league info and the current week
league_info = query.get_league_info()
# current_week = league_info.current_week
current_week=1

# get the scoreboard for the current week so we can get the start and end dates
scoreboard = query.get_league_scoreboard_by_week(chosen_week=current_week)
week_start = scoreboard.matchups[0].week_start
week_end = scoreboard.matchups[0].week_end

week_start = datetime.datetime.strptime(scoreboard.matchups[0].week_start, "%Y-%m-%d").date()
week_end   = datetime.datetime.strptime(scoreboard.matchups[0].week_end, "%Y-%m-%d").date()
dates_in_week = [week_start + datetime.timedelta(days=i) 
                 for i in range((week_end - week_start).days + 1)]

teams = query.get_league_teams()
# print(teams)
# print(query.get_team_roster_player_info_by_date(1, chosen_date=week_start.strftime("%Y-%m-%d")))

# for date in dates_in_week:
#     print(f"=== {date} ===")
#     for team in teams:
#         roster = query.get_team_roster_player_info_by_date(team.team_id, chosen_date=date.strftime("%Y-%m-%d"))
#         bench_players = [p for p in roster if p.selected_position.position == "BN"]

#         print(f"{team.name} bench players:")
#         for player in bench_players:
#             print(f"  {player.name.full}")

