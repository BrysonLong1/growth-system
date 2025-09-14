# backend/services/decay_update.py
from backend.models.source_page import SourcePage

def update_page_decayed_posterior(page: SourcePage, successes: int, trials: int):
    lam = page.lambda_decay or 0.95
    page.s_tilde = lam * (page.s_tilde or 0.0) + successes
    page.n_tilde = lam * (page.n_tilde or 0.0) + trials
    a0, b0 = 1.0, 1.0
    page.a = a0 + page.s_tilde
    page.b = b0 + (page.n_tilde - page.s_tilde)
