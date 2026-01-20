import random
from django.shortcuts import render
from .models import Team

def landing(request):
    teams = Team.objects.all()
    team_a, team_b = random.sample(list(teams),2)
    print("team a from landing view:")
    print(team_a)
    print("team b from landing view:")
    print(team_b)
    result = simulate_match(team_a, team_b)
    return render(request, "simulator/landing.html", {
        "team_a": team_a,
        "team_b": team_b,
        "result": result,
    })

def simulate_match(team_a,team_b):
    """sim matches functions based on rating"""
    print("team a rating:")
    print(team_a.rating)
    print("team b rating:")
    print(team_b.rating)
    score_a = team_a.rating
    score_b = team_b.rating
    if score_a > score_b:
        winner = team_a
        print("team a has a better score")
    elif score_b > score_a:
        winner = team_b
        print("team b has a better score")
    else:
        winner = None

    return {
        "team_a_score": score_a,
        "team_b_score": score_b,
        "winner": winner,
    }
