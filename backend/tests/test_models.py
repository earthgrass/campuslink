from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.category import Category
from app.models.enums import MarketType, TransactionMode
from app.models.school import Campus, School
from app.models.user import User


def test_foundation_models_persist_with_relations(db_session: Session) -> None:
    school = School(code="TEST", name="测试大学")
    db_session.add(school)
    db_session.flush()
    campus = Campus(school_id=school.id, code="MAIN", name="主校区")
    db_session.add(campus)
    db_session.flush()
    user = User(
        wechat_openid="dev:model-test",
        nickname="模型测试",
        school_id=school.id,
        campus_id=campus.id,
    )
    category = Category(
        code="BOOK",
        name="教材",
        market_type=MarketType.GOODS,
        transaction_mode=TransactionMode.DIRECT,
        max_amount=Decimal("1000.00"),
    )
    db_session.add_all([user, category])
    db_session.commit()

    loaded = db_session.scalar(select(User).where(User.wechat_openid == "dev:model-test"))
    assert loaded is not None
    assert loaded.school_id == school.id
    assert loaded.campus_id == campus.id
    assert db_session.scalar(select(Category).where(Category.code == "BOOK")) is not None

