# backend/models/candidate.py
from backend.utils.db import db
from backend.models import TimestampMixin

class Candidate(db.Model, TimestampMixin):
    __tablename__ = "candidates"
    id = db.Column(db.Integer, primary_key=True)
    business_id = db.Column(db.Integer, db.ForeignKey("businesses.id"), nullable=False)
    source_page_id = db.Column(db.Integer, db.ForeignKey("source_pages.id"), nullable=False)
    batch_id = db.Column(db.Integer, db.ForeignKey("follow_batches.id"), nullable=False)

    handle = db.Column(db.String(255), nullable=False)
    is_public = db.Column(db.Boolean, default=True)
    followers = db.Column(db.Integer, default=0)
    following = db.Column(db.Integer, default=0)
    mutuals = db.Column(db.Integer, default=0)
    ff_ratio = db.Column(db.Float, default=0.0)
    bio_tags = db.Column(db.Text, default="")
    city_campus = db.Column(db.String(120), default="")

    total_posts = db.Column(db.Integer, default=0)
    posts_window = db.Column(db.Integer, default=0)  # k<=20
    er10 = db.Column(db.Float, default=0.0)  # engagement proxy over window
    likes_hidden = db.Column(db.Boolean, default=False)
    comments_hidden = db.Column(db.Boolean, default=False)
    days_since_last = db.Column(db.Integer, default=9999)
    posts_30d = db.Column(db.Integer, default=0)

    pm_pred = db.Column(db.Float, default=0.0)      # ML probability
    prob_followback = db.Column(db.Float, default=0.0)
    prob_ci_low = db.Column(db.Float, default=0.0)
    prob_ci_high = db.Column(db.Float, default=0.0)
    confidence = db.Column(db.String(16), default="low")

    followed = db.Column(db.Boolean, default=False)
