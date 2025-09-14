# ml/model.py
# Minimal calibrated logistic-like scorer. Replace with a trained model later.
import math
from ml.features import recency_score, engagement_clip

def logistic(z: float) -> float:
    return 1.0 / (1.0 + math.exp(-max(min(z, 20), -20)))

def score_candidate_ml(c) -> float:
    R = recency_score(getattr(c, "days_since_last", 9999))
    er = engagement_clip(getattr(c, "er10", 0.0))
    ff_ratio = getattr(c, "following", 0) / max(1, getattr(c, "followers", 0)) if getattr(c, "followers", 0) > 0 else 0.0
    mutuals = min(getattr(c, "mutuals", 0), 10)
    z = -1.5 + 0.8*er + 0.5*R + 0.05*mutuals - 0.2*ff_ratio + (0.1 if getattr(c, "is_public", True) else -0.1)
    bio = (getattr(c, "bio_tags", "") or "").lower()
    for k in ("nightlife", "stem", "gym", "venue", "promoter", "engineering", "campus", "club"):
        if k in bio:
            z += 0.08
    return logistic(z)
