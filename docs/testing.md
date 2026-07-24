# 测试说明

## 后端

```bash
docker compose run --rm backend pytest
docker compose run --rm backend ruff check app tests
docker compose run --rm backend mypy app
```

当前覆盖健康检查、统一 404、模拟登录创建与幂等更新、JWT 鉴权、参数校验，以及四类基础模型的持久化关系。单元/接口测试使用独立内存 SQLite；Compose 验收另行使用真实 PostgreSQL 和 Redis。

## 管理后台

```bash
docker compose run --rm admin-web npm run test
docker compose run --rm admin-web npm run build
```

## 小程序

```bash
cd miniprogram
npm install
npm run test
npm run build:h5
npm run build:mp-weixin
```

CI 对三个工程分别执行测试和构建。后续业务模块必须增加 PostgreSQL 集成测试与端到端流程测试。

依赖审计：

```bash
cd admin-web && npm audit
cd miniprogram && npm audit
```

管理后台当前审计为 0。小程序使用 DCloud `vue3` 精确兼容版本，其构建期传递依赖仍有上游 advisories，详见第一轮交付说明。
