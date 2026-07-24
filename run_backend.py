"""
CampusLink Backend One-Click Launcher (SQLite, No Docker)
Usage: python run_backend.py
Then visit: http://localhost:8000/docs
"""
import os, sys, subprocess, webbrowser

PROJECT = os.path.dirname(os.path.abspath(__file__))
BACKEND = os.path.join(PROJECT, "backend")
sys.path.insert(0, BACKEND)

def main():
    print("=" * 50)
    print(" CampusLink Demo Launcher")
    print("=" * 50)

    # Step 1: install dependencies
    print("\n[1/3] Checking dependencies...")
    try:
        import fastapi, uvicorn, sqlalchemy, pydantic, jwt
        print("[OK] Dependencies installed")
    except ImportError:
        print("[!] Installing dependencies...")
        req = os.path.join(BACKEND, "requirements.txt")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", req, "-q"])

    # Step 2: set env vars (SQLite mode)
    os.environ["APP_ENV"] = "development"
    os.environ["ENABLE_DEV_LOGIN"] = "true"
    os.environ["JWT_SECRET_KEY"] = "campuslink-demo-dev-secret-key-super-long-ok"
    os.environ["DATABASE_URL"] = "sqlite+pysqlite:///campuslink_demo.db"

    # Remove old DB for clean start
    old_db = os.path.join(BACKEND, "campuslink_demo.db")
    if os.path.exists(old_db):
        os.remove(old_db)
        print("[OK] Removed old database")
    os.environ.setdefault("REDIS_URL", "redis://localhost:6379/0")
    os.environ.setdefault("CORS_ORIGINS", "http://localhost:5173,http://localhost:5174")

    # Step 3: init database + seed data
    print("\n[2/3] Initializing database and demo data...")
    os.chdir(BACKEND)

    from app.db.base import Base
    from app.db.session import engine, SessionLocal
    from app.models import Campus, Category, School, Supply, SupplyImage, Demand, Response, Order, User
    from app.models.enums import (
        SupplyStatus, DemandStatus, VerificationStatus,
        MarketType, TransactionMode, RiskLevel,
    )
    from datetime import UTC, datetime
    from decimal import Decimal

    Base.metadata.create_all(bind=engine)

    with SessionLocal() as db:
        from sqlalchemy import select

        school = db.scalar(select(School).where(School.code == "DEMO_UNIVERSITY"))
        if not school:
            school = School(code="DEMO_UNIVERSITY", name="Demo University")
            db.add(school); db.flush()

        campus = db.scalar(select(Campus).where(
            Campus.school_id == school.id, Campus.code == "MAIN"
        ))
        if not campus:
            campus = Campus(school_id=school.id, code="MAIN", name="Main Campus")
            db.add(campus); db.flush()

        categories_data = [
            ("BOOK", "Textbook", MarketType.GOODS, Decimal("1000")),
            ("STUDY_SUPPLY", "Study Supplies", MarketType.GOODS, Decimal("1000")),
            ("SMALL_DIGITAL", "Digital", MarketType.GOODS, Decimal("5000")),
            ("SPORTS_ITEM", "Sports", MarketType.GOODS, Decimal("2000")),
            ("DORM_ITEM", "Dorm", MarketType.GOODS, Decimal("2000")),
        ]
        cats = {}
        for code, name, mtype, max_amt in categories_data:
            c = db.scalar(select(Category).where(Category.code == code))
            if not c:
                c = Category(code=code, name=name, market_type=mtype,
                            transaction_mode=TransactionMode.QUOTE,
                            risk_level=RiskLevel.LOW, max_amount=max_amt,
                            daily_publish_limit=10)
                db.add(c); db.flush()
            cats[code] = c

        def get_user(oid, nick):
            u = db.scalar(select(User).where(User.wechat_openid == oid))
            if not u:
                u = User(wechat_openid=oid, nickname=nick, school_id=school.id,
                        campus_id=campus.id,
                        verification_status=VerificationStatus.VERIFIED)
                db.add(u); db.flush()
            return u

        seller = get_user("dev:seller-001", "XiaoMing (Seller)")
        buyer = get_user("dev:buyer-001", "XiaoHong (Buyer)")
        get_user("dev:student-001", "Test Student")

        if not db.scalar(select(Supply).limit(1)):
            items = [
                ("Calculus Textbook 7th Ed", "Almost new, minor notes", 35, "ALMOST_NEW", None, "BOOK"),
                ("Mechanical Keyboard IKBC C87", "Half year, great condition", 120, "GOOD", "IKBC", "SMALL_DIGITAL"),
                ("LED Desk Lamp", "3-level dimming, foldable", 25, "GOOD", "Xiaomi", "DORM_ITEM"),
                ("English Exam Prep 2024", "Brand new, unopened", 18, "NEW", None, "BOOK"),
                ("Badminton Racket NR-700", "80% new, 3 balls included", 80, "GOOD", "Yonex", "SPORTS_ITEM"),
                ("Python Crash Course 3rd Ed", "Slightly worn corner", 22, "USED", None, "BOOK"),
            ]
            for title, desc, price, cond, brand, cat_code in items:
                s = Supply(
                    supplier_id=seller.id, category_id=cats[cat_code].id,
                    school_id=school.id, campus_id=campus.id,
                    title=title, description=desc, price=price,
                    condition=cond, brand=brand,
                    status=SupplyStatus.PUBLISHED,
                    published_at=datetime.now(UTC),
                )
                db.add(s); db.flush()
                db.add(SupplyImage(
                    supply_id=s.id,
                    image_url="https://placehold.co/400x300/E11D48/white?text=No+Image",
                    sort_order=0,
                ))

        if not db.scalar(select(Demand).limit(1)):
            demands_data = [
                ("Wanted: Linear Algebra Textbook", "Tongji 6th or 7th edition", 10, 25, "BOOK"),
                ("Wanted: Monitor 24inch+", "1080P+, no dead pixels", 200, 500, "SMALL_DIGITAL"),
                ("Wanted: Bed Foldable Table", "For laptop on bed", 10, 30, "DORM_ITEM"),
            ]
            for title, desc, bmin, bmax, cat_code in demands_data:
                db.add(Demand(
                    requester_id=buyer.id, category_id=cats[cat_code].id,
                    school_id=school.id, campus_id=campus.id,
                    title=title, description=desc,
                    budget_min=bmin, budget_max=bmax,
                    status=DemandStatus.OPEN,
                    published_at=datetime.now(UTC),
                ))

        db.commit()

    print("[OK] Database ready (SQLite)")

    # Step 4: start server
    print("\n[3/3] Starting server...")
    print("-" * 50)
    print("  Swagger UI:  http://localhost:8080/docs")
    print("  Supplies:    http://localhost:8080/api/v1/supplies")
    print("  Demands:     http://localhost:8080/api/v1/demands")
    print("  Dev Login:   POST /api/v1/auth/dev-login")
    print("  Demo users:  dev:seller-001 / dev:buyer-001")
    print("-" * 50)

    webbrowser.open("http://localhost:8080/docs")

    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8080, reload=True)

if __name__ == "__main__":
    main()
