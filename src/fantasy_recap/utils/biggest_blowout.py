from yfpy.query import YahooFantasySportsQuery

def biggest_blowout(query: YahooFantasySportsQuery, week: int):
    scoreboard = query.get_league_scoreboard_by_week(chosen_week=week)
    matchups = scoreboard.matchups

    biggest_blowout = {"winning_team": None, "losing_team": None, "margin": float("-inf")}

    for matchup in matchups:
        team1, team2 = matchup.teams
        score1 = float(team1.team_points.total)
        score2 = float(team2.team_points.total)
        
        margin = abs(score1 - score2)
        if margin > biggest_blowout["margin"]:
            if score1 > score2:
                biggest_blowout = {"winning_team": team1.name, "losing_team": team2.name, "margin": margin}
            else:
                biggest_blowout = {"winning_team": team2.name, "losing_team": team1.name, "margin": margin}

    return biggest_blowout
            



    