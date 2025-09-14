# backend/app.py
from flask import Flask
from flask_cors import CORS
from backend.utils.db import db, migrate
from backend.config import Config
from backend.routes.auth_routes import auth_bp
from backend.routes.page_routes import page_bp
from backend.routes.candidate_routes import candidate_bp
from backend.routes.batch_routes import batch_bp
from backend.routes.analytics_routes import analytics_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app)

    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(page_bp, url_prefix="/api/pages")
    app.register_blueprint(candidate_bp, url_prefix="/api/candidates")
    app.register_blueprint(batch_bp, url_prefix="/api/batches")
    app.register_blueprint(analytics_bp, url_prefix="/api/analytics")

    @app.route("/api/health")
    def health():
        return {"ok": True}

    return app

app = create_app()
