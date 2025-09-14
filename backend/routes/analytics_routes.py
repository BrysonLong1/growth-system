# backend/routes/analytics_routes.py
from flask import Blueprint, request, jsonify
from backend.utils.db import db
from backend.models.source_page import SourcePage
from backend.models.candidate import Candidate
from backend.models.outcome import Outcome
from backend.services.decay_update import update_page_decayed_posterior
from backend.services.allocation import recommend_allocation

analytics_bp = Blueprint("analytics", __name__)

@analytics_bp.post("/update_page_yield")
def update_page_yield():
    data = request.json or {}
    page_id = data["page_id"]
    s_new = int(data.get("successes", 0))
    n_new = int(data.get("trials", 0))
    page = SourcePage.query.get_or_404(page_id)
    update_page_decayed_posterior(page, s_new, n_new)
    db.session.commit()
    return jsonify({"a": page.a, "b": page.b, "s_tilde": page.s_tilde, "n_tilde": page.n_tilde})

@analytics_bp.get("/allocation")
def allocation():
    business_id = request.args.get("business_id", type=int)
    total = request.args.get("total", default=150, type=int)
    pages = SourcePage.query.filter_by(business_id=business_id).all()
    plan = recommend_allocation(pages, total)
    return jsonify(plan)

@analytics_bp.post("/label_outcome")
def label_outcome():
    data = request.json or {}
    cand_id = data["candidate_id"]
    followed_back = bool(data.get("followed_back_7d", False))
    engaged_30d = bool(data.get("engaged_30d", False))
    out = Outcome(candidate_id=cand_id, followed_back_7d=followed_back, engaged_30d=engaged_30d)
    db.session.add(out)
    db.session.commit()
    return {"ok": True}
