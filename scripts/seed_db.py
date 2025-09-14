# scripts/seed_db.py
import os
from backend.app import create_app
from backend.utils.db import db
from backend.models.business import Business
from backend.models.source_page import SourcePage

app = create_app()
with app.app_context():
    db.create_all()
    names = ["Ezz Design", "TEL", "MathArena", "Tropix", "Lanyard"]
    for n in names:
        if not Business.query.filter_by(name=n).first():
            db.session.add(Business(name=n, anchor_bio=f"Anchor bio for {n}"))
    db.session.commit()
    biz = Business.query.filter_by(name="TEL").first()
    if biz and not SourcePage.query.filter_by(handle="@campusbars").first():
        db.session.add(SourcePage(business_id=biz.id, handle="@campusbars", niche="bars", audience_fit=0.8))
        db.session.commit()
    print("Seed complete.")
