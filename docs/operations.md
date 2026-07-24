# 运营与维护配置（第一轮）

## 演示数据

```bash
docker compose exec backend python -m app.commands.seed_demo_data
```

该命令幂等创建示范大学、主校区、文档允许的六个分类及一个已认证演示用户。演示用户仅供本地验证，不代表正式认证流程。

## 开发管理员

```bash
docker compose exec backend python -m app.commands.create_admin --external-id admin --nickname 管理员
```

该命令创建或提升 `dev:admin` 用户。第一轮尚未开放管理业务接口，角色只作为后续 RBAC 的基础数据。

## Worker 检查

```bash
docker compose exec worker celery -A app.tasks.celery_app:celery_app inspect ping
```

## 日常检查

- `docker compose ps`：容器状态。
- `curl http://localhost:8000/health`：数据库与 Redis 连通性。
- `docker compose logs --tail=200 backend worker`：API 与异步任务日志。
- 每日执行数据库备份并校验文件大小；每月在隔离环境完成恢复演练。

