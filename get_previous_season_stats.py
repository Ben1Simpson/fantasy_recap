from yfpy.query import YahooFantasySportsQuery
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


query = YahooFantasySportsQuery(
    league_id="38192",
    game_code="nhl",
    game_id = 453
)

highest = {"manager": None, "score": float("-inf")}
lowest = {"manager": None, "score": float("inf")}


for i in range(1,25):
    all_matchups = query.get_league_scoreboard_by_week(chosen_week=i)

    for matchup in all_matchups.matchups:
        for team in  matchup.teams:
            score = float(team.team_points.total)

            if score > highest["score"]:
                highest = {"manager": team.managers[0].nickname, "score": score}

            if score < lowest["score"]:
                lowest = {"manager": team.managers[0].nickname, "score": score}

print(highest)
print(lowest)


    