# backend/routes/page_routes.py
from flask import Blueprint, request, jsonify
from backend.utils.db import db
from backend.models.source_page import SourcePage

page_bp = Blueprint("pages", __name__)

@page_bp.post("/")
def create_page():
    data = request.json or {}
    sp = SourcePage(
        business_id=data["business_id"],
        handle=data["handle"],
        niche=data.get("niche",""),
        audience_fit=float(data.get("audience_fit", 0.0)),
        lambda_decay=float(data.get("lambda_decay", 0.95)),
    )
    db.session.add(sp)
    db.session.commit()
    return jsonify({"id": sp.id})

@page_bp.get("/")
def list_pages():
    business_id = request.args.get("business_id", type=int)
    q = SourcePage.query
    if business_id:
        q = q.filter_by(business_id=business_id)
    pages = q.order_by(SourcePage.id.desc()).all()
    return jsonify([
        {
            "id": p.id,
            "business_id": p.business_id,
            "handle": p.handle,
            "niche": p.niche,
            "audience_fit": p.audience_fit,
            "a": p.a, "b": p.b,
            "s_tilde": p.s_tilde, "n_tilde": p.n_tilde,
        } for p in pages
    ])
