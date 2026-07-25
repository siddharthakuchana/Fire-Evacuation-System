def hazard_score(temp, smoke, flame):
    return 0.5 * temp + 0.3 * smoke + 0.2 * flame

def is_dangerous(score):
    return score > 60