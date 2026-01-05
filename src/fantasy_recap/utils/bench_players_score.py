from yfpy.query import YahooFantasySportsQuery
import datetime

def bench_players_score(query: YahooFantasySportsQuery, week: int):
    # get the bench players score for each team for the given week
    scoreboard = query.get_league_scoreboard_by_week(chosen_week=week)

    week_start = datetime.datetime.strptime(scoreboard.matchups[0].week_start, "%Y-%m-%d").date()
    week_end   = datetime.datetime.strptime(scoreboard.matchups[0].week_end, "%Y-%m-%d").date()

    dates_in_week = [week_start + datetime.timedelta(days=i) 
                    for i in range((week_end - week_start).days + 1)]

    # get a list of team names and initialize their bench scores to 0
    teams = query.get_league_teams()
    teams_bench_scores = {team.name: 0 for team in teams}

    for date in dates_in_week:
        for team in teams:
            roster = query.get_team_roster_player_info_by_date(team.team_id, chosen_date=date.strftime("%Y-%m-%d"))
            bench_players = [p for p in roster if p.selected_position.position == "BN"]
            
            for player in bench_players:
                teams_bench_scores[team.name] += player.player_points_value

    best_bench_team = max(teams_bench_scores, key=teams_bench_scores.get)
    best_bench = {"team": best_bench_team, "bench_score": teams_bench_scores[best_bench_team]}

    return best_bench


