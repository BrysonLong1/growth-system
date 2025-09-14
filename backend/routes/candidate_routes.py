# backend/routes/candidate_routes.py
from flask import Blueprint, request, jsonify
from backend.utils.db import db
from backend.models.candidate import Candidate
from backend.services.scoring import score_candidate

candidate_bp = Blueprint("candidates", __name__)

@candidate_bp.post("/")
def create_candidate():
    data = request.json or {}
    c = Candidate(
        business_id=data["business_id"],
        source_page_id=data["source_page_id"],
        batch_id=data["batch_id"],
        handle=data["handle"],
        is_public=bool(data.get("is_public", True)),
        followers=int(data.get("followers", 0)),
        following=int(data.get("following", 0)),
        mutuals=int(data.get("mutuals", 0)),
        ff_ratio=float(data.get("ff_ratio", 0.0)),
        bio_tags=data.get("bio_tags", ""),
        city_campus=data.get("city_campus", ""),
        total_posts=int(data.get("total_posts", 0)),
        posts_window=int(data.get("posts_window", 0)),
        er10=float(data.get("er10", 0.0)),
        likes_hidden=bool(data.get("likes_hidden", False)),
        comments_hidden=bool(data.get("comments_hidden", False)),
        days_since_last=int(data.get("days_since_last", 9999)),
        posts_30d=int(data.get("posts_30d", 0)),
        followed=bool(data.get("followed", False)),
    )
    db.session.add(c)
    db.session.flush()

    scored = score_candidate(c)
    c.pm_pred = scored["pm_pred"]
    c.prob_followback = scored["prob"]
    c.prob_ci_low = scored["ci_low"]
    c.prob_ci_high = scored["ci_high"]
    c.confidence = scored["confidence"]

    db.session.commit()
    return jsonify({
        "id": c.id,
        "prob": c.prob_followback,
        "ci": [c.prob_ci_low, c.prob_ci_high],
        "confidence": c.confidence
    })

@candidate_bp.get("/")
def list_candidates():
    batch_id = request.args.get("batch_id", type=int)
    q = Candidate.query
    if batch_id:
        q = q.filter_by(batch_id=batch_id)
    items = q.order_by(Candidate.id.desc()).limit(500).all()
    return jsonify([
        {
            "id": c.id,
            "handle": c.handle,
            "prob": c.prob_followback,
            "ci": [c.prob_ci_low, c.prob_ci_high],
            "confidence": c.confidence,
            "source_page_id": c.source_page_id,
            "business_id": c.business_id,
            "batch_id": c.batch_id
        } for c in items
    ])
