# 数据库设计（第一轮）

首次迁移：`backend/alembic/versions/20260724_0001_initial_foundation.py`。

## 表

- `schools`：学校编码、名称、启用状态和时间戳。
- `campuses`：归属学校、校区编码、名称、地址、状态和时间戳；学校内编码唯一。
- `categories`：父分类、编码、名称、市场类型、成交方式、风险级别、审核配置、金额与每日发布限制。
- `users`：开发/微信标识、基础资料、学校/校区关联、预留学院/专业 ID、角色、账户状态、认证状态、信用摘要和时间字段。

主键统一使用 UUID。枚举值在应用层校验，并在首个 PostgreSQL 迁移中增加检查约束。`users.school_id` 和 `users.campus_id` 删除策略为 `SET NULL`；`campuses.school_id` 为 `CASCADE`。

学院、专业、身份认证、商品、需求和订单等表不属于第一轮，不在本迁移中提前创建。

## 迁移原则

- 禁止在生产环境直接修改表结构。
- 每次变更生成独立 Alembic revision，并同时提供 downgrade。
- 提交前在空数据库执行 `alembic upgrade head`，再验证 downgrade/upgrade。

