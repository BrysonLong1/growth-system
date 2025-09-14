# backend/models/follow_batch.py
from backend.utils.db import db
from backend.models import TimestampMixin

class FollowBatch(db.Model, TimestampMixin):
    __tablename__ = "follow_batches"
    id = db.Column(db.Integer, primary_key=True)
    business_id = db.Column(db.Integer, db.ForeignKey("businesses.id"), nullable=False)
    date_str = db.Column(db.String(16), nullable=False)  # YYYY-MM-DD
    total_target = db.Column(db.Integer, default=150)
    closed = db.Column(db.Boolean, default=False)
