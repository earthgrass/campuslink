# CampusLink MVP 交易闭环审计

审计日期：2026-07-24  
审计分支：`feature/mvp-transaction-flow`  
审计基线：`c1249d1 feat: CampusLink campus second-hand trading platform demo`

## 1. 工程与运行基线

- 后端目录：`backend/`，FastAPI + SQLAlchemy + Alembic。
- 前端目录：`admin-web/`，Vue 3 + Pinia + Vue Router + Axios。
- 数据库：Docker Compose 使用 PostgreSQL 16；仓库另有本地 SQLite 演示启动方式。
- API 前缀：`/api/v1`，健康检查例外为 `/health`。
- 认证：开发环境 `POST /api/v1/auth/dev-login` 签发 JWT；受保护接口使用 Bearer Access Token。
- 后端标准启动：`docker compose up -d --build`；容器内先执行 `alembic upgrade head`，再运行 Uvicorn。
- 前端标准启动：Compose 中运行 Vite；本地可执行 `npm.cmd run dev -- --host 0.0.0.0`。
- 审计时 `http://localhost:5173` 可访问，但 `http://localhost:8000/health` 与
  `http://localhost:18000/health` 均无响应；Docker daemon 也未处于可连接状态。
- 审计前 Git 工作区干净，原分支为 `master`，无未提交文件。

## 2. 当前已有接口

| 方法 | 路径 | 审计结果 |
| --- | --- | --- |
| GET | `/health` | 存在，检查数据库与 Redis |
| POST | `/api/v1/auth/dev-login` | 存在，仅非生产环境开发登录 |
| GET | `/api/v1/auth/me` | 存在 |
| GET/POST | `/api/v1/supplies` | 列表、创建存在 |
| GET/PATCH | `/api/v1/supplies/{id}` | 详情、编辑存在 |
| POST | `/api/v1/supplies/{id}/publish` | 存在 |
| POST | `/api/v1/supplies/{id}/off-shelf` | 存在 |
| GET/POST | `/api/v1/demands` | 列表、创建存在 |
| GET/PATCH | `/api/v1/demands/{id}` | 详情、编辑存在 |
| POST | `/api/v1/demands/{id}/cancel` | 存在 |
| GET/POST | `/api/v1/demands/{id}/responses` | 存在，但响应列表无权限过滤 |
| POST | `/api/v1/demands/responses/{id}/select` | 存在，但无行锁、幂等和唯一约束 |
| GET | `/api/v1/orders/my` | 存在 |
| GET | `/api/v1/orders/{id}` | 存在，已限制参与者 |
| POST | `/api/v1/orders/{id}/confirm` | 存在，但买卖双方均可确认 |
| POST | `/api/v1/orders/{id}/complete` | 存在，但买卖双方均可完成且未联动业务对象 |
| POST | `/api/v1/orders/{id}/cancel` | 存在，但未恢复商品状态 |

## 3. 缺少或不完整的接口

- 缺少数据库驱动的 `GET /api/v1/categories`。
- 缺少从商品直接创建订单的接口。
- 商品详情未返回分类、校区和 `seller: UserSummary`。
- 求购详情未返回分类、校区、响应数量和 `requester: UserSummary`。
- 响应未返回 `responder: UserSummary`，缺少撤回与拒绝接口。
- 响应创建缺少“一名用户对一个需求仅一个有效响应”、关联商品所有权和报价正数校验。
- 选择响应缺少需求行锁、唯一订单约束、并发保护、关联商品预留和状态历史。
- 订单详情缺少参与者摘要、关联标的摘要、状态历史和后端计算的可执行动作。
- 订单确认未限定卖家/服务提供者，完成未限定买家/需求发布者。
- 订单完成未将商品更新为 `SOLD`，也未将求购更新为 `COMPLETED`。
- 订单取消未将预留商品恢复为 `PUBLISHED`。

## 4. 当前数据模型

- 基础模型：`User`、`School`、`Campus`、`Category`。
- 交易模型：`Supply`、`SupplyImage`、`Demand`、`Response`、`Order`。
- 商品状态：`DRAFT → PUBLISHED → RESERVED → SOLD`，另有
  `OFF_SHELF/REJECTED/EXPIRED`。
- 求购状态：`DRAFT → OPEN → RESPONDED → SELECTED/IN_PROGRESS → COMPLETED`，
  另有 `CANCELLED/EXPIRED`。
- 响应状态：`PENDING → SELECTED/REJECTED/WITHDRAWN/EXPIRED`。
- 订单状态：`PENDING_CONFIRMATION → CONFIRMED → COMPLETED`，另有买家取消、
  卖家取消和争议状态。
- 当前数据库没有响应有效唯一约束、需求订单唯一约束、商品有效订单唯一约束和订单状态历史表。

## 5. 当前前端路由

- `/` 首页
- `/login` 开发登录
- `/market` 商品市场
- `/demands` 求购广场
- `/publish` 发布商品
- `/orders` 我的订单

缺少 `/supply/:id`、`/demand/:id`、求购发布页和 `/order/:id`。首页、商品卡片和
求购卡片均未跳转到详情页。

## 6. 当前前端数据问题

- 商品发布和分类筛选硬编码 `BOOK` 等 code，并把 code 直接作为 `category_id` 提交；
  后端按 UUID 校验，因此请求为 422。
- Axios 已从 `localStorage` 附加 Access Token，但没有统一 401 处理；Pinia 启动时也没有恢复
  `GET /auth/me`，所以刷新后界面登录态丢失。
- 多数页面吞掉异常，用户看不到加载失败原因。
- “我的订单”已连接真实 API，但没有订单详情，且按钮没有按参与者角色限制。

## 7. 本轮计划修改范围

- 后端：分类路由/schema；用户摘要；商品、求购、响应、订单 schema、repository、
  service 和 route；交易唯一约束与状态历史迁移；MVP 自动化测试。
- 前端：集中 API 类型与错误处理；登录恢复；商品/求购/订单详情；求购发布；
  现有列表卡片跳转；商品发布改用真实分类 UUID；订单动作按后端返回结果展示。
- 文档：本审计、MVP 验证和最终交付结果。

## 8. 兼容性与迁移风险

- 现有 PostgreSQL/SQLite 演示数据必须保留；迁移只能增量添加索引、字段和状态历史表。
- 在新增唯一索引前必须检查历史重复数据；迁移会只约束“有效状态”，避免已取消订单阻止再次交易。
- SQLite 不提供 PostgreSQL 同等级别的 `SELECT FOR UPDATE`；生产并发安全主要依赖 PostgreSQL
  行锁与数据库唯一索引，SQLite 测试依赖唯一索引验证最终不变量。
- 仓库中的 `run_backend.py` 当前会删除本地 `campuslink_demo.db`，与本轮“不重置数据库”要求冲突；
  本轮不得用其原样启动，需改为增量建表/迁移和幂等 seed。
- 当前后端只实现 Access Token；本轮采用 `localStorage + 启动恢复 + 401 清理` 的最低改动方案。
  这是开发期临时实现，生产环境应升级为短期 Access Token 配合 HttpOnly Cookie 或安全的
  Refresh Token 轮换机制。
