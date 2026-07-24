# 部署与迁移

## 本地开发

1. 复制 `.env.example` 为 `.env` 并填写本地值；仓库工作区已生成一个被忽略的本地开发 `.env`。
2. 执行 `docker compose up -d --build`。
3. 执行 `docker compose ps`，确认各服务 healthy/running。
4. 打开 `http://localhost:8000/docs` 和 `http://localhost:5173`。

Backend 容器每次启动先运行 `alembic upgrade head`，空数据库可自动完成初始化。

## 手动迁移

```bash
docker compose run --rm backend alembic upgrade head
docker compose run --rm backend alembic current
docker compose run --rm backend alembic downgrade base
```

## 生产要点

- 使用 Ubuntu LTS、Docker、Nginx 和 HTTPS。
- 删除本机 `.env` 并通过受控密钥系统提供生产环境变量。
- 设置 `APP_ENV=production`、`APP_DEBUG=false`、`ENABLE_DEV_LOGIN=false`。
- 不暴露 PostgreSQL、Redis 和 MinIO API 公网端口。
- 为数据库和对象存储配置独立持久卷、每日备份、至少七天保留及每月恢复演练。
- 部署迁移前先备份，并在同版本预发布环境验证 upgrade/downgrade。

## 备份恢复

`scripts/backup_database.sh` 使用 `pg_dump` 生成 gzip 文件。`scripts/restore_database.sh` 将指定文件输入 `psql`；恢复会修改目标数据库，必须先确认环境和备份文件。

