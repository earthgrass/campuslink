# 安全说明（第一轮）

- 所有密码、JWT 密钥和外部连接信息经环境变量注入；`.env` 被 Git 忽略。
- `.env.example` 仅含占位值，生产部署前必须替换。
- 开发模拟登录在生产环境强制关闭，即使误设 `ENABLE_DEV_LOGIN=true` 也不会开放。
- JWT 包含 subject、token type、签发/过期时间和唯一 JTI；`/auth/me` 仅接受 access token。
- 账户为暂停、封禁或删除状态时禁止模拟登录。
- 参数由 Pydantic 校验；数据库查询使用 SQLAlchemy 参数化表达式。
- CORS 只读取显式环境变量白名单。
- 日志记录 request ID、路径、状态码和耗时，不记录密码、JWT 或连接字符串。

第一轮未开放正式微信登录、Refresh Token 轮换/吊销、业务权限和限流；这些会随身份与校园模块实现。

