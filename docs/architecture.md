# 架构说明

## 形态

CampusLink 第一阶段采用模块化单体和前后端分离架构：

- `backend`：FastAPI + SQLAlchemy 2 + Alembic，对外提供唯一业务 API。
- `postgres`：主要事实来源，所有表结构变化只经 Alembic。
- `redis`：健康检查、后续缓存/限流/幂等和 Celery 队列基础。
- `worker`：与后端共享代码的 Celery Worker，本轮提供可调用的 ping 任务。
- `minio`：本地对象存储基础，本轮尚未开放上传业务。
- `admin-web`：Vue 3 管理后台，当前提供真实运行状态检查和开发登录验证。
- `miniprogram`：uni-app 小程序，当前提供真实运行状态检查。

## 后端分层

- `api`：路由和依赖注入，不承载持久化细节。
- `schemas`：请求、响应和统一响应模型。
- `services`：用例编排与事务边界。
- `repositories`：数据库查询与写入。
- `models`：SQLAlchemy 模型。
- `core`：配置、安全、异常、日志和中间件。
- `tasks`：后台任务。
- `commands`：演示数据和运维命令。

后续模块按同一边界扩展，不拆分微服务。

