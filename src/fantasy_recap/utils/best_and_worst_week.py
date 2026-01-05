from yfpy.query import YahooFantasySportsQuery

def best_and_worst_week(query: YahooFantasySportsQuery, week: int):
    scoreboard = query.get_league_scoreboard_by_week(chosen_week=week)
    matchups = scoreboard.matchups

    # get a list of team names and initialize their score to 0
    teams = query.get_league_teams()
    team_score = {team.name: 0 for team in teams}

    for matchup in matchups:
        for team in matchup.teams:
            team_score[team.name] = float(team.team_points.total)

    best_team = max(team_score, key=team_score.get)
    worst_team = min(team_score, key=team_score.get)

    best_week = {"team": best_team, "score": team_score[best_team]}
    worst_week = {"team": worst_team, "score": team_score[worst_team]}

    return best_week, worst_week