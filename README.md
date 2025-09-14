# README.md
# Growth System
Run dev stack:
1) docker compose up -d db
2) python -m venv .venv && . .venv/bin/activate && pip install -r backend/requirements.txt
3) export DATABASE_URL=sqlite:///growth.db && python scripts/seed_db.py
4) FLASK run via `python -m backend.wsgi`
5) cd frontend && npm install && npm run dev
