# scripts/export_reports.py
from backend.app import create_app
from backend.models.source_page import SourcePage

def run():
    app = create_app()
    with app.app_context():
        rows = SourcePage.query.all()
        print("page_id,handle,a,b,mean")
        for r in rows:
            mean = (r.a) / (r.a + r.b) if (r.a + r.b) > 0 else 0.0
            print(f"{r.id},{r.handle},{r.a:.2f},{r.b:.2f},{mean:.4f}")

if __name__ == "__main__":
    run()
