# scripts/daily_update.py
# Nightly job: pull outcomes, update decayed page posteriors.
from backend.app import create_app
from backend.utils.db import db
from backend.models.candidate import Candidate
from backend.models.source_page import SourcePage
from backend.models.outcome import Outcome
from backend.services.meta_api import meta_api
from backend.services.decay_update import update_page_decayed_posterior

def run():
    app = create_app()
    with app.app_context():
        # Fetch candidates followed in last 7d without outcome
        cands = Candidate.query.filter_by(followed=True).all()
        handles = [c.handle for c in cands]
        fb_map = meta_api.fetch_follow_back_outcomes(handles)
        page_counts = {}
        for c in cands:
            if not Outcome.query.filter_by(candidate_id=c.id).first():
                fb = bool(fb_map.get(c.handle, False))
                db.session.add(Outcome(candidate_id=c.id, followed_back_7d=fb, engaged_30d=False))
                key = c.source_page_id
                page_counts.setdefault(key, [0,0])
                page_counts[key][1] += 1
                if fb: page_counts[key][0] += 1
        for pid, (s, n) in page_counts.items():
            page = SourcePage.query.get(pid)
            if page:
                update_page_decayed_posterior(page, s, n)
        db.session.commit()
        print("Daily update complete.")

if __name__ == "__main__":
    run()
