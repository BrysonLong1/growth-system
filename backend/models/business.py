# backend/models/business.py
from backend.utils.db import db
from backend.models import TimestampMixin

class Business(db.Model, TimestampMixin):
    __tablename__ = "businesses"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), unique=True, nullable=False)  # Ezz Design, TEL, MathArena, Tropix, Lanyard
    anchor_bio = db.Column(db.Text, default="")
