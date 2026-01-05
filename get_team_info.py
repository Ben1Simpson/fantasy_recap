from yfpy.query import YahooFantasySportsQuery
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

query = YahooFantasySportsQuery(
    league_id="28489",
    game_code="nhl",
    game_id = 465
)

teams = query.get_league_teams()

for team in teams:
    print(f"Team: {team.name}, Team ID: {team.team_id}")