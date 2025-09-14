# backend/models/outcome.py
from backend.utils.db import db
from backend.models import TimestampMixin

class Outcome(db.Model, TimestampMixin):
    __tablename__ = "outcomes"
    id = db.Column(db.Integer, primary_key=True)
    candidate_id = db.Column(db.Integer, db.ForeignKey("candidates.id"), nullable=False)
    followed_back_7d = db.Column(db.Boolean, default=False)
    engaged_30d = db.Column(db.Boolean, default=False)
