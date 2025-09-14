# ml/features.py
import math

def recency_score(days_since_last: int | None, half_life_days: float = 45.0) -> float:
    if days_since_last is None:
        return 0.0
    return math.exp(-days_since_last / half_life_days)

def engagement_clip(er: float) -> float:
    er = 0.0 if er is None else er
    return max(0.0, min(er, 0.2))
