# ml/change_point.py
# Simple posterior predictive surprise check.
import math

def posterior_predictive_surprise(a: float, b: float, s: int, n: int) -> float:
    """
    Approximate how surprising (s of n) is under Beta(a,b) prior predictive.
    This is a rough tail-probability using normal approximation to Beta-Binomial.
    """
    p = a / (a + b)
    var = n * p * (1 - p) * ((a + b + n) / (a + b + 1)) / (a + b + n)
    sd = math.sqrt(max(var, 1e-9))
    z = abs(s - n * p) / max(sd, 1e-9)
    # 2-sided tail under normal
    # Φ(-z) * 2 ~ surprise
    tail = math.erfc(z / math.sqrt(2))
    return tail
