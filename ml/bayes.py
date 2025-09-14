# ml/bayes.py
import math

def beta_mean(a: float, b: float) -> float:
    a = max(a, 1e-9); b = max(b, 1e-9)
    return a / (a + b)

def beta_var(a: float, b: float) -> float:
    a = max(a, 1e-9); b = max(b, 1e-9)
    denom = (a + b) ** 2 * (a + b + 1)
    return (a * b) / max(denom, 1e-9)

def normal_ci_from_beta(a: float, b: float, z: float = 1.96) -> tuple[float, float]:
    m = beta_mean(a, b)
    v = beta_var(a, b)
    sd = math.sqrt(v)
    return max(0.0, m - z * sd), min(1.0, m + z * sd)
