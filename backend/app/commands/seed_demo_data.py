from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal

from sqlalchemy import select

from app.db.session import SessionLocal
from app.models.category import Category
from app.models.demand import Demand
from app.models.enums import (
    DemandStatus,
    MarketType,
    RiskLevel,
    SupplyStatus,
    TransactionMode,
    VerificationStatus,
)
from app.models.order import Order
from app.models.response import Response
from app.models.school import Campus, School
from app.models.supply import Supply, SupplyImage
from app.models.user import User

CATEGORIES = [
    ("BOOK", "教材", MarketType.GOODS, TransactionMode.DIRECT, Decimal("1000.00")),
    ("STUDY_SUPPLY", "学习用品", MarketType.GOODS, TransactionMode.DIRECT, Decimal("1000.00")),
    ("SMALL_DIGITAL", "小型数码", MarketType.GOODS, TransactionMode.DIRECT, Decimal("5000.00")),
    ("SPORTS_ITEM", "体育用品", MarketType.GOODS, TransactionMode.DIRECT, Decimal("2000.00")),
    ("DORM_ITEM", "宿舍用品", MarketType.GOODS, TransactionMode.DIRECT, Decimal("2000.00")),
    ("ERRAND_PICKUP", "取快递", MarketType.ERRAND, TransactionMode.CLAIM, Decimal("100.00")),
]

DEMO_SUPPLIES = [
    {
        "title": "高等数学（第七版）上下册",
        "description": "几乎全新，只有上册前两章有少量笔记。考研必备教材。",
        "price": 35.00,
        "condition": "ALMOST_NEW",
        "original_price": 79.00,
        "quantity": 1,
        "category_code": "BOOK",
    },
    {
        "title": "机械键盘 IKBC C87 青轴",
        "description": "用了半年，成色很好，键帽无磨损，带原装线。",
        "price": 120.00,
        "condition": "GOOD",
        "brand": "IKBC",
        "model": "C87",
        "original_price": 299.00,
        "quantity": 1,
        "category_code": "SMALL_DIGITAL",
    },
    {
        "title": "宿舍用台灯 LED 护眼",
        "description": "三档调光，可折叠，不占空间。毕业出清。",
        "price": 25.00,
        "condition": "GOOD",
        "brand": "小米",
        "original_price": 69.00,
        "quantity": 1,
        "category_code": "DORM_ITEM",
    },
    {
        "title": "考研英语真题（2024版）全新未拆",
        "description": "买多了没用到，全新未拆封，附赠答题卡。",
        "price": 18.00,
        "condition": "NEW",
        "original_price": 45.00,
        "quantity": 1,
        "category_code": "BOOK",
    },
    {
        "title": "尤尼克斯羽毛球拍 NR-700",
        "description": "8成新，线有轻微磨损，送3个球。",
        "price": 80.00,
        "condition": "GOOD",
        "brand": "尤尼克斯",
        "model": "NR-700",
        "original_price": 350.00,
        "quantity": 1,
        "category_code": "SPORTS_ITEM",
    },
    {
        "title": "Python编程：从入门到实践（第3版）",
        "description": "计算机专业必读，书角有点折，内容完整。",
        "price": 22.00,
        "condition": "USED",
        "original_price": 69.00,
        "quantity": 1,
        "category_code": "BOOK",
    },
]

DEMO_DEMANDS = [
    {
        "title": "求购线性代数教材（同济版）",
        "description": "需要同济大学出版的线性代数，第六版或第七版都可以，不要太旧。",
        "budget_min": 10.00,
        "budget_max": 25.00,
        "category_code": "BOOK",
    },
    {
        "title": "求购二手显示器 24寸以上",
        "description": "宿舍用，24-27寸都可以，1080P以上分辨率，无坏点。",
        "budget_min": 200.00,
        "budget_max": 500.00,
        "category_code": "SMALL_DIGITAL",
    },
    {
        "title": "求购床上折叠桌",
        "description": "宿舍上床下桌那种小折叠桌，能放笔记本电脑就行。",
        "budget_min": 10.00,
        "budget_max": 30.00,
        "category_code": "DORM_ITEM",
    },
]


def main() -> None:
    with SessionLocal() as db:
        # ---- schools & campuses ----
        school = db.scalar(select(School).where(School.code == "DEMO_UNIVERSITY"))
        if school is None:
            school = School(code="DEMO_UNIVERSITY", name="示范大学")
            db.add(school)
            db.flush()

        campus = db.scalar(
            select(Campus).where(Campus.school_id == school.id, Campus.code == "MAIN")
        )
        if campus is None:
            campus = Campus(school_id=school.id, code="MAIN", name="主校区", address="示范路 1 号")
            db.add(campus)
            db.flush()

        # ---- categories ----
        for code, name, market_type, transaction_mode, max_amount in CATEGORIES:
            if db.scalar(select(Category).where(Category.code == code)) is None:
                db.add(
                    Category(
                        code=code, name=name, market_type=market_type,
                        transaction_mode=transaction_mode, risk_level=RiskLevel.LOW,
                        max_amount=max_amount, daily_publish_limit=10,
                    )
                )
        db.flush()

        # ---- users ----
        def get_or_create_user(openid: str, nickname: str) -> User:
            user = db.scalar(select(User).where(User.wechat_openid == openid))
            if user is None:
                user = User(
                    wechat_openid=openid, nickname=nickname,
                    school_id=school.id, campus_id=campus.id,
                    verification_status=VerificationStatus.VERIFIED,
                )
                db.add(user)
                db.flush()
            return user

        seller = get_or_create_user("dev:seller-001", "小明（卖家）")
        buyer = get_or_create_user("dev:buyer-001", "小红（买家）")

        # ---- supplies ----
        book_category = db.scalar(select(Category).where(Category.code == "BOOK"))
        digital_category = db.scalar(select(Category).where(Category.code == "SMALL_DIGITAL"))
        dorm_category = db.scalar(select(Category).where(Category.code == "DORM_ITEM"))
        sports_category = db.scalar(select(Category).where(Category.code == "SPORTS_ITEM"))
        cat_map = {
            "BOOK": book_category,
            "SMALL_DIGITAL": digital_category,
            "DORM_ITEM": dorm_category,
            "SPORTS_ITEM": sports_category,
        }

        existing_supplies = db.scalar(select(Supply).limit(1))
        if existing_supplies is None:
            for item in DEMO_SUPPLIES:
                cat = cat_map.get(item["category_code"])
                if cat is None:
                    continue
                supply = Supply(
                    supplier_id=seller.id,
                    category_id=cat.id,
                    school_id=school.id,
                    campus_id=campus.id,
                    title=item["title"],
                    description=item.get("description"),
                    price=item["price"],
                    condition=item.get("condition"),
                    brand=item.get("brand"),
                    model=item.get("model"),
                    original_price=item.get("original_price"),
                    quantity=item.get("quantity", 1),
                    status=SupplyStatus.PUBLISHED,
                    published_at=datetime.now(UTC),
                )
                db.add(supply)
                db.flush()
                # add placeholder image
                db.add(SupplyImage(supply_id=supply.id, image_url="https://placehold.co/400x400/cyan/white?text=No+Image", sort_order=0))

        # ---- demands ----
        existing_demands = db.scalar(select(Demand).limit(1))
        if existing_demands is None:
            for item in DEMO_DEMANDS:
                cat = cat_map.get(item["category_code"])
                if cat is None:
                    continue
                demand = Demand(
                    requester_id=buyer.id,
                    category_id=cat.id,
                    school_id=school.id,
                    campus_id=campus.id,
                    title=item["title"],
                    description=item.get("description"),
                    budget_min=item.get("budget_min"),
                    budget_max=item.get("budget_max"),
                    status=DemandStatus.OPEN,
                    published_at=datetime.now(UTC),
                )
                db.add(demand)

        # also ensure student-001 exists
        get_or_create_user("dev:student-001", "测试同学")

        db.commit()
        print("Demo data is ready.")


if __name__ == "__main__":
    main()

