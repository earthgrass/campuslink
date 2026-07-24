from __future__ import annotations

import argparse

from sqlalchemy import select

from app.db.session import SessionLocal
from app.models.enums import UserRole
from app.models.user import User


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create or promote a local development administrator"
    )
    parser.add_argument("--external-id", required=True, help="Development login external ID")
    parser.add_argument("--nickname", default="管理员", help="Administrator nickname")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    openid = f"dev:{args.external_id}"
    with SessionLocal() as db:
        user = db.scalar(select(User).where(User.wechat_openid == openid))
        if user is None:
            user = User(wechat_openid=openid, nickname=args.nickname, role=UserRole.ADMIN)
            db.add(user)
        else:
            user.nickname = args.nickname
            user.role = UserRole.ADMIN
        db.commit()
        db.refresh(user)
        print(f"Administrator ready: {user.id} ({user.nickname})")


if __name__ == "__main__":
    main()
