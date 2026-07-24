# API 设计（第一轮）

除根健康检查外，统一前缀为 `/api/v1`。响应格式：

```json
{
  "success": true,
  "data": {},
  "message": "ok",
  "request_id": "uuid",
  "error": null
}
```

错误响应保持同一结构，`error` 包含稳定错误码和可选详情。客户端可以提供 `X-Request-ID`，否则服务端生成并在响应头和正文返回。

## 已实现接口

### `GET /health`

真实执行 PostgreSQL `SELECT 1` 和 Redis `PING`。全部可用返回 200；任一依赖不可用返回 503，并标明具体依赖状态。

### `POST /api/v1/auth/dev-login`

仅 `APP_ENV` 非 production 且 `ENABLE_DEV_LOGIN=true` 时可用。参数：

```json
{"external_id":"student-001","nickname":"测试同学"}
```

接口按 `dev:<external_id>` 幂等创建或更新真实用户记录，返回 JWT access/refresh token 和用户摘要。

### `GET /api/v1/auth/me`

要求 `Authorization: Bearer <access_token>`，解析并校验 JWT 后从数据库读取当前用户。

其余工程文档中列出的业务 API 将按后续开发顺序实现，不提供伪接口。

