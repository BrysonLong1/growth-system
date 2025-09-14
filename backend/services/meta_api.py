# backend/services/meta_api.py
# Minimal wrapper/stub around Meta Graph API so the rest of the system compiles.
# Swap these with real Graph calls once your app is approved and tokens are set.
import os
from typing import List, Dict
import datetime as dt

class MetaAPI:
    def __init__(self, access_token: str | None = None):
        self.access_token = access_token or os.getenv("META_ACCESS_TOKEN", "")

    def fetch_follow_back_outcomes(self, candidate_handles: List[str]) -> Dict[str, bool]:
        """
        Placeholder that simulates whether a handle followed back.
        Replace with real mapping from your stored platform IDs to outcomes.
        """
        # For MVP return False so pipeline works deterministically.
        return {h: False for h in candidate_handles}

    def fetch_recent_post_stats(self, handle: str) -> Dict:
        """
        Placeholder for last-N post stats. Return basic structure if needed.
        """
        today = dt.date.today()
        return {
            "handle": handle,
            "posts": [],
            "last_post_date": today.isoformat(),
            "likes_hidden": False,
            "comments_hidden": False
        }

meta_api = MetaAPI()
