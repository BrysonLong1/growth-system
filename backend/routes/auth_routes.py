# backend/routes/auth_routes.py
from flask import Blueprint, jsonify

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    # Stubbed for MVP. Plug real auth later.
    return jsonify({"token": "dev-token"})
