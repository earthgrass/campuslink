from fastapi import APIRouter

from app.api.routes import auth, demands, orders, supplies

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["认证"])
api_router.include_router(supplies.router, prefix="/supplies", tags=["商品"])
api_router.include_router(demands.router, prefix="/demands", tags=["求购"])
api_router.include_router(orders.router, prefix="/orders", tags=["订单"])

