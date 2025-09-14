# backend/routes/batch_routes.py
from flask import Blueprint, request, jsonify
from backend.utils.db import db
from backend.models.follow_batch import FollowBatch

batch_bp = Blueprint("batches", __name__)

@batch_bp.post("/")
def create_batch():
    data = request.json or {}
    b = FollowBatch(
        business_id=data["business_id"],
        date_str=data["date_str"],
        total_target=int(data.get("total_target", 150))
    )
    db.session.add(b)
    db.session.commit()
    return jsonify({"id": b.id})

@batch_bp.post("/close/<int:batch_id>")
def close_batch(batch_id):
    batch = FollowBatch.query.get_or_404(batch_id)
    batch.closed = True
    db.session.commit()
    return jsonify({"ok": True})
