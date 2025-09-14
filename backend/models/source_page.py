# backend/models/source_page.py
from backend.utils.db import db
from backend.models import TimestampMixin

class SourcePage(db.Model, TimestampMixin):
    __tablename__ = "source_pages"
    id = db.Column(db.Integer, primary_key=True)
    business_id = db.Column(db.Integer, db.ForeignKey("businesses.id"), nullable=False)
    handle = db.Column(db.String(255), nullable=False)
    niche = db.Column(db.String(120), default="")
    audience_fit = db.Column(db.Float, default=0.0)  # embedding cosine
    # Decayed Beta posterior params (a, b)
    a = db.Column(db.Float, default=1.0)
    b = db.Column(db.Float, default=1.0)
    s_tilde = db.Column(db.Float, default=0.0)  # decayed successes
    n_tilde = db.Column(db.Float, default=0.0)  # decayed trials
    lambda_decay = db.Column(db.Float, default=0.95)
