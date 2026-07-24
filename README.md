# CampusLink 校园双向需求交易平台

CampusLink 是面向单校试点的校园双向需求交易与即时服务平台。本仓库当前严格完成工程落地文档的“Agent 第一轮执行任务”：可运行的工程基础、四类基础数据模型、开发模拟登录、健康检查、小程序与管理后台骨架、演示数据和自动化测试。

## 当前范围

已实现：

- Monorepo、Docker Compose、FastAPI、PostgreSQL、Redis、MinIO、Celery Worker。
- Alembic 首次迁移：`users`、`schools`、`campuses`、`categories`。
- 统一 API 响应、异常处理、请求 ID 和结构化日志。
- 真实依赖数据库与 Redis 的 `GET /health`。
- 仅开发环境启用的 `POST /api/v1/auth/dev-login`，以及用于验证令牌的 `GET /api/v1/auth/me`。
- Vue 3 管理后台，可实时检查后端状态并执行模拟登录。
- uni-app 小程序骨架，可实时检查后端状态。
- 幂等演示数据和管理员创建命令。
- 后端、管理后台和小程序基础自动化测试与 CI。

尚未实现：微信正式登录、校园认证审核、商品、求购、报价、匹配、消息、订单、取快递、评价、举报和完整业务管理界面。这些均属于后续轮次。

## 快速启动

仓库包含一个仅供本机开发使用且被 Git 忽略的 `.env`。首次分享或部署时应复制 `.env.example` 为 `.env` 并替换所有密码和密钥。

```bash
docker compose up -d --build
```

若宿主机默认端口已被其他服务占用，可临时覆盖，例如 PowerShell：

```powershell
$env:BACKEND_PORT=18000
$env:VITE_API_BASE_URL='http://localhost:18000'
docker compose up -d
```

服务地址：

- 后端：<http://localhost:8000>
- Swagger：<http://localhost:8000/docs>
- 管理后台：<http://localhost:5173>
- MinIO Console：<http://localhost:9001>

查看状态：

```bash
docker compose ps
docker compose logs -f backend
```

停止服务：

```bash
docker compose down
```

清理容器和本地数据卷（会删除本地开发数据）：

```bash
docker compose down -v
```

## 数据库迁移

Compose 启动时会自动执行迁移。也可以手动执行：

```bash
docker compose run --rm backend alembic upgrade head
docker compose run --rm backend alembic downgrade base
docker compose run --rm backend alembic current
```

创建新迁移：

```bash
docker compose run --rm backend alembic revision --autogenerate -m "change description"
```

## 演示数据与管理员

```bash
docker compose exec backend python -m app.commands.seed_demo_data
docker compose exec backend python -m app.commands.create_admin --external-id admin --nickname 管理员
```

演示数据脚本可以重复执行，不会重复插入同一学校、校区、分类或用户。

## 自动化测试

完整测试：

```bash
docker compose run --rm backend pytest
docker compose run --rm backend ruff check app tests
docker compose run --rm backend mypy app
docker compose run --rm admin-web npm run test
docker run --rm -v "${PWD}/miniprogram:/app" -w /app node:22-alpine sh -c "npm install && npm run test && npm run build:h5"
```

管理后台构建：

```bash
docker compose run --rm admin-web npm run build
```

## 模拟登录示例

模拟登录在 `APP_ENV=production` 或 `ENABLE_DEV_LOGIN=false` 时强制关闭。

```bash
curl -X POST http://localhost:8000/api/v1/auth/dev-login \
  -H "Content-Type: application/json" \
  -d '{"external_id":"student-001","nickname":"测试同学"}'
```

把返回的 `access_token` 作为 Bearer Token：

```bash
curl http://localhost:8000/api/v1/auth/me -H "Authorization: Bearer <access_token>"
```

## 数据备份与恢复

Linux/macOS/Git Bash：

```bash
bash scripts/backup_database.sh
bash scripts/restore_database.sh backups/campuslink_YYYYMMDD_HHMMSS.sql.gz
```

恢复会覆盖同名数据库中的对象，务必只对已确认的目标环境执行。详细说明见 `docs/deployment.md` 与 `docs/operations.md`。

## 文档

- `docs/architecture.md`：工程架构与模块边界
- `docs/database-design.md`：本轮表结构与迁移策略
- `docs/api-design.md`：本轮真实 API
- `docs/security.md`：开发登录与配置安全
- `docs/deployment.md`：部署、迁移、备份恢复
- `docs/testing.md`：测试范围与命令
- `docs/operations.md`：演示数据和日常操作
- `docs/round-1-delivery.md`：第一轮交付清单
