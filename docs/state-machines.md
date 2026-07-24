# 状态机说明

第一轮尚未创建供给、需求或订单，因此不提前实现业务状态机。

当前仅定义并持久化基础枚举：

- 用户：`ACTIVE`、`LIMITED`、`SUSPENDED`、`BANNED`、`DELETED`。
- 校园认证：`UNVERIFIED`、`PENDING`、`VERIFIED`、`REJECTED`、`EXPIRED`。
- 学校/校区/分类：`ACTIVE`、`INACTIVE`。

后续实现需求和订单时必须按工程落地文档第 10 节建立服务端状态机及状态历史表，前端不得直接写状态。

