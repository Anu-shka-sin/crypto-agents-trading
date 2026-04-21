def kelly_fraction(p, b):
    """
    p = probability of win
    b = odds
    """
    return (p * (b + 1) - 1) / b