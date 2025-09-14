# backend/utils/decorators.py
from functools import wraps
from flask import request, jsonify

def require_token(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        # Minimal token check for MVP. Replace with real auth.
        token = request.headers.get("Authorization", "").replace("Bearer ", "")
        if not token:
            return jsonify({"error": "unauthorized"}), 401
        return fn(*args, **kwargs)
    return wrapper
