# backend/services/scoring.py
import math
from dataclasses import dataclass
from typing import Dict
from backend.models.source_page import SourcePage
from backend.utils.db import db

def logistic(z: float) -> float:
    return 1.0 / (1.0 + math.exp(-max(min(z, 20), -20)))

def beta_ci(alpha: float, beta: float, q_low=0.025, q_high=0.975):
    # Simple Wilson-like approximation for speed (replace with scipy if available)
    mean = alpha / (alpha + beta)
    var = (alpha * beta) / (((alpha + beta) ** 2) * (alpha + beta + 1))
    sd = math.sqrt(max(var, 1e-9))
    z = 1.96
    return max(0.0, mean - z * sd), min(1.0, mean + z * sd)

def _ml_score_stub(c) -> float:
    # Minimal calibrated-like feature mix; replace with real model later
    features = []
    ff = (c.following / max(1, c.followers)) if c.followers > 0 else 0.0
    R = math.exp(-c.days_since_last / 45.0) if c.days_since_last is not None else 0.0
    er = min(max(c.er10, 0.0), 0.2)
    mutuals = min(c.mutuals, 10)
    base = -1.5
    z = base + 0.8 * er + 0.5 * R + 0.05 * mutuals - 0.2 * ff + (0.1 if c.is_public else -0.1)
    z += 0.15 if "nightlife" in (c.bio_tags or "").lower() else 0.0
    z += 0.15 if "stem" in (c.bio_tags or "").lower() else 0.0
    z += 0.15 if "gym" in (c.bio_tags or "").lower() else 0.0
    return logistic(z)

def _kappa_ml(c) -> float:
    # Evidence strength based on post regime and visibility
    k = 20.0
    if c.total_posts < 5:
        k = 5.0
    elif c.total_posts >= 40:
        k = 40.0
    if c.likes_hidden or c.comments_hidden or not c.is_public:
        k *= 0.75
    return k

def _get_page_prior(c) -> SourcePage:
    return SourcePage.query.get(c.source_page_id)

def score_candidate(c) -> Dict[str, float]:
    pm = _ml_score_stub(c)
    # Recency soft adjustment
    R = math.exp(-c.days_since_last / 45.0) if c.days_since_last is not None else 0.0
    pm_adj = pm * (0.6 + 0.4 * R)

    # Priors
    page = _get_page_prior(c)
    a_p, b_p = (page.a or 1.0), (page.b or 1.0)

    # Fuse as pseudo-counts
    kappa = _kappa_ml(c)
    a0 = a_p + kappa * pm_adj
    b0 = b_p + kappa * (1 - pm_adj)
    mean = a0 / (a0 + b0)
    ci_low, ci_high = beta_ci(a0, b0)

    var = (a0 * b0) / (((a0 + b0) ** 2) * (a0 + b0 + 1))
    conf = "high" if var < 0.002 else ("medium" if var < 0.008 else "low")

    return {"pm_pred": pm_adj, "prob": mean, "ci_low": ci_low, "ci_high": ci_high, "confidence": conf}
