from pathlib import Path

from yfpy.query import YahooFantasySportsQuery

query = YahooFantasySportsQuery(
    league_id="513356",
    game_code="nfl",
    game_id=3,
    yahoo_consumer_key="dj0yJmk9MEo1YXpNTUYyb0MyJmQ9WVdrOVFsZE9ZM0JSY1hjbWNHbzlNQT09JnM9Y29uc3VtZXJzZWNyZXQmc3Y9MCZ4PTIy",
    yahoo_consumer_secret="6ad18733dcbe1a3122d08ec171ee6af4e7333b13",
    env_file_location=Path(".env")
)

query.save_access_token_data_to_env_file(
    env_file_location=Path("."), 
    save_json_to_var_only=True
)