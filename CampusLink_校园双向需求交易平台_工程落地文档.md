# 校园双向需求交易与即时服务平台
## 完整工程落地文档（Agent 执行规格）

> 项目代号：CampusLink  
> 目标形态：基于校园身份认证的双向需求交易与即时服务平台  
> 第一阶段试点：单学校、单校区或单学院  
> 第一阶段核心场景：二手教材出售、二手教材求购、普通物品求购、取快递任务  
> 第一阶段暂不开放：代课、代考、代写、泄题、考试答案交易、违规课程资料交易、平台自营外卖、跨校交易  
> 文档用途：直接交给开发 Agent，作为产品、架构、开发、测试、部署和验收的统一依据

---

# 0. Agent 总指令

你需要从零构建一个可以真实部署、真实注册、真实发布需求、真实响应、真实预约、真实履约和真实评价的校园双向交易平台。

开发过程中必须遵守以下原则：

1. 优先完成 MVP，不得提前开发复杂功能。
2. 每次修改代码时，优先输出可完整替换的完整文件，而不是只给局部代码片段。
3. 所有核心功能必须真实可运行，不允许只完成静态页面或伪接口。
4. 所有接口必须包含参数校验、异常处理、权限校验、幂等控制和必要日志。
5. 所有数据库变更必须通过迁移文件管理。
6. 所有敏感配置必须使用环境变量，不得硬编码。
7. 必须提供 README、部署文档、接口文档、数据库文档、测试文档和运营配置说明。
8. 第一阶段采用模块化单体架构，不拆微服务。
9. 第一阶段不接入复杂 AI 模型，匹配先使用规则引擎。
10. 第一阶段不引入平台钱包、保证金、提现、分账和复杂退款系统。
11. 任何涉及代课、代考、代写、考试泄题、违规资料交易的功能必须明确禁止。
12. 任何涉及高风险物品、违法物品、危险物品和高敏感个人信息的场景必须拒绝接入。
13. 所有用户界面使用中文，代码、数据库字段、接口路径和变量命名使用英文。
14. 所有核心业务状态必须通过状态机管理，禁止前端直接修改状态。
15. 所有管理端操作必须写入审计日志。
16. 所有订单和需求必须保留完整状态变化记录。
17. 每完成一个阶段，必须输出：已完成内容、文件清单、数据库变更、接口清单、测试结果、已知问题和下一阶段任务。
18. 未经需求文档允许，不得自行扩大业务范围。
19. 遇到模糊需求时，优先选择简单、可维护、可真实上线的实现。
20. 项目成功标准不是代码量，而是能否完成真实的“发布需求—响应—选择—履约—评价”闭环。

---

# 1. 项目背景

当前校园交易和服务需求主要分散在微信群、校园墙、二手群、闲鱼、校内论坛、熟人介绍、临时兼职群、快递代取群和课程资料群。

现有方式存在以下问题：

1. 信息容易被新消息淹没。
2. 用户很难持续搜索和筛选。
3. 买家通常只能等待卖家发布。
4. 卖家不知道哪些人正在真实求购。
5. 需求真假难以判断。
6. 校园身份无法有效验证。
7. 沟通、报价、预约、履约缺少统一流程。
8. 交易完成后没有信用沉淀。
9. 放鸽子、虚假需求和恶意接单缺少约束。
10. 各类服务分散在不同群聊中，无法共享身份、信用和匹配系统。
11. 微信群管理员可能通过高额信息费、入群费或前几单抽成获利。
12. 用户没有统一的申诉、举报和纠纷处理入口。

本项目不是单纯的二手书平台，也不是把所有校园功能堆在一个应用中。

本项目的核心是：

> 建立一个以校园身份为基础，允许用户发布供给、发布需求、响应订单、报价、抢单、预约、履约和评价的双向校园交易市场。

---

# 2. 产品定位

## 2.1 核心定位

CampusLink 是一个：

> 基于校园身份认证的双向需求交易与即时服务平台。

平台提供四个核心入口：

1. 我要卖
2. 我要买
3. 我要找人做
4. 我可以接单

## 2.2 核心创新

传统校园交易平台通常只支持：

> 卖家发布商品 → 买家搜索 → 买家联系卖家

本平台增加：

> 买家发布需求 → 潜在卖家或服务者响应 → 多人报价或抢单 → 买家选择

未来再增加：

> 系统根据商品、需求、位置、预算、时间和信用自动匹配。

## 2.3 第一阶段目标

第一阶段只验证四个闭环：

- 卖家发布教材或普通学习用品，买家搜索、咨询、预约、面交、评价。
- 买家发布求购需求，卖家提交商品或报价，买家选择，完成面交。
- 买家发布取快递任务，认证服务者抢单，完成取件和送达，买家确认并评价。
- 系统根据 ISBN、关键词、校区、预算、截止时间等条件向潜在用户推送匹配结果。

## 2.4 第一阶段非目标

第一阶段不开发：

- 独立 Android 或 iOS App
- 平台钱包、在线担保支付、自动分账、提现、押金体系
- 跨校交易
- 平台自营外卖或商家餐饮入驻
- 物流配送网络
- AI 大模型自动接单
- 复杂推荐算法
- 社交动态、校园社区、短视频、直播、积分商城、竞价拍卖
- 代课、代考、代写、泄题、考试答案交易、课程设计代做、论文代写、规避查重服务

---

# 3. 目标用户

## 3.1 需求发布者

典型用户包括求购教材或学习用品的学生、需要代取快递的学生、需要临时校园帮助的学生，以及后续需要合法技能服务的学生。

核心诉求：

- 快速发布需求
- 明确预算、时间和地点
- 获得多个真实响应
- 比较报价和信用
- 降低被放鸽子的概率
- 出现问题时可以申诉

## 3.2 商品卖家

典型用户包括出售教材、学习用品、闲置数码或体育用品的学生，以及毕业清仓学生。

核心诉求：

- 快速发布
- 获得真实买家
- 发现正在求购同类商品的人
- 减少重复沟通
- 快速完成校内面交

## 3.3 任务服务者

典型用户包括有空闲时间、正好经过快递站或希望获得小额校园兼职收入的学生。

核心诉求：

- 看到真实需求
- 低成本接单
- 明确任务内容和报酬
- 避免虚假订单
- 完成后及时获得确认
- 累积信用和评价

## 3.4 管理员

管理员负责学校和校园配置、校园认证审核、内容审核、订单风控、举报处理、用户封禁、违规内容治理、课程教材数据管理、运营数据和审计日志。

---

# 4. 业务分区

平台必须划分为三个独立但共享基础设施的市场。

## 4.1 闲置物品市场

交易对象：

- 教材
- 考研考证资料
- 计算器和绘图工具
- 学习用品
- 小型数码产品
- 体育用品
- 宿舍用品
- 其他允许的校园闲置物品

交易模式：

- 卖家发布
- 买家求购
- 卖家响应求购
- 多人报价
- 系统推荐
- 校内面交

## 4.2 校园任务市场

第一阶段只支持取快递，后续再评估已购买外卖的校内代取、送文件、校内小件搬运和代买日用品。

交易模式：

- 买家发布固定报酬任务
- 服务者抢单
- 买家确认或系统锁定
- 服务者履约
- 上传凭证
- 买家确认完成
- 双方评价

## 4.3 技能与学习市场

后续可以支持软件教学、编程答疑、PPT 美化、摄影、视频剪辑、语言陪练、合规课程辅导、公开资料整理和学习方法指导。

严格禁止：

- 代课、代考、代写
- 代做课程设计和论文
- 泄题、售卖未公开考试答案
- 传播未经授权的教师内部资料
- 帮助用户规避学校考核
- 帮助用户规避查重和学术审查

---

# 5. 成交机制

平台不能只有一种“抢单”方式。

## 5.1 固定价格抢单

适合取快递、代取外卖、校内送文件、简单搬运和代买日用品。

特点：

- 买家提前设置报酬
- 第一个满足条件的服务者抢单
- 可设置买家确认
- 可设置短时间取消
- 适合高度标准化任务

## 5.2 多人报价

适合求购商品、摄影、PPT 美化、软件教学和非标准化任务。

响应者提交：

- 报价
- 预计完成时间
- 商品或服务描述
- 图片或案例
- 补充条件

买家从多个响应中选择。

## 5.3 系统自动匹配

第一阶段使用规则引擎，根据商品 ISBN、类别、关键词、学校、校区、预算、时间、服务范围、信用和履约率推荐潜在对象。

第一阶段只做推荐和推送，不替用户直接确认交易。

---

# 6. 第一阶段 MVP 范围

## 6.1 必须完成的业务

1. 教材出售
2. 教材求购
3. 普通物品求购
4. 取快递任务

## 6.2 第一阶段允许的分类

```text
BOOK
STUDY_SUPPLY
SMALL_DIGITAL
SPORTS_ITEM
DORM_ITEM
ERRAND_PICKUP
```

## 6.3 第一阶段禁止发布的内容

```text
CLASS_SUBSTITUTION
EXAM_SUBSTITUTION
ASSIGNMENT_WRITING
THESIS_WRITING
EXAM_LEAK
EXAM_ANSWER
PLAGIARISM_EVASION
ILLEGAL_GOODS
DANGEROUS_GOODS
MEDICINE
ALCOHOL
TOBACCO
PERSONAL_DATA
ACCOUNT_TRADING
```

---

# 7. 核心用户流程

## 7.1 用户注册与认证

1. 用户微信授权登录。
2. 用户选择学校、校区、学院和专业。
3. 用户完成校园身份认证。
4. 管理员或学校邮箱完成认证。
5. 用户获得 VERIFIED 状态。
6. 认证后才能发布、响应、抢单和评价。

## 7.2 卖家发布商品

1. 点击“我要卖”。
2. 选择商品分类。
3. 教材支持扫描 ISBN。
4. 填写商品标题、描述、成色、价格和照片。
5. 选择校区和面交地点。
6. 提交发布。
7. 系统进行基础审核。
8. 商品进入 PUBLISHED。
9. 系统匹配已有求购。
10. 潜在买家收到通知。

## 7.3 买家发布求购

1. 点击“我要买”。
2. 选择分类。
3. 教材填写 ISBN、课程或书名。
4. 填写预算、成色、期望时间和校区。
5. 发布需求。
6. 系统向潜在卖家推送。
7. 卖家提交报价和商品。
8. 买家查看报价。
9. 买家选择一名卖家。
10. 创建交易订单。
11. 双方预约面交。
12. 双方确认完成。
13. 双方评价。

## 7.4 发布取快递任务

1. 点击“我要找人做”。
2. 选择取快递。
3. 填写快递站、包裹重量等级、送达区域、最晚送达时间和报酬。
4. 发布任务。
5. 符合条件的服务者收到推送。
6. 服务者抢单。
7. 需求方确认或系统直接锁定。
8. 双方进入订单会话。
9. 需求方在订单中安全提交取件码。
10. 服务者取件并上传凭证。
11. 服务者送达。
12. 需求方确认完成。
13. 双方评价。

## 7.5 服务者抢单

1. 点击“我可以接单”。
2. 查看同校区任务。
3. 按类型、报酬、距离和截止时间筛选。
4. 点击抢单。
5. 系统校验认证、账号状态、冲突订单、接单上限和任务条件。
6. 抢单成功后锁定任务。
7. 进入订单详情和会话。
8. 完成任务并等待确认。

---

# 8. 角色与权限

## 游客

可以浏览、搜索和查看公开信息，不能发布、响应、抢单、发消息、创建订单、评价和举报。

## 已登录未认证用户

可以浏览、收藏、完善资料和提交认证，不能参与交易。

## 已认证用户

可以发布商品和需求、报价、抢单、发消息、创建订单、完成订单、评价、举报和拉黑。

## 版主

可以审核普通内容、处理普通举报、下架内容和限制部分功能。

## 管理员

可以审核身份、管理用户和订单、配置学校与分类、处理申诉、配置风控并查看运营数据。

## 超级管理员

可以管理管理员、查看完整审计日志、永久封禁和修改平台级规则。

---

# 9. 功能模块

## 9.1 身份与用户模块

功能：

- 微信登录和开发环境模拟登录
- Access Token 与 Refresh Token
- 用户资料
- 校园身份认证
- 账号状态
- 黑名单
- 注销账号
- 个人信息导出
- 用户信用摘要

用户状态：

```text
ACTIVE
LIMITED
SUSPENDED
BANNED
DELETED
```

认证状态：

```text
UNVERIFIED
PENDING
VERIFIED
REJECTED
EXPIRED
```

## 9.2 学校与校区模块

实体：

- School
- Campus
- College
- Major
- PickupPoint
- DeliveryZone
- ExpressStation

管理员可以配置可用校区、面交地点、快递站、可配送区域、任务开放时间和禁用类型。

## 9.3 分类模块

一级分类：

```text
GOODS
WANTED_GOODS
ERRAND
SKILL
LEARNING_RESOURCE
```

第一阶段仅开放前三项。

分类支持：

- 分类名称与图标
- 发布字段模板
- 成交机制
- 是否人工审核
- 是否开放
- 是否需要额外认证
- 风险等级
- 最大金额
- 每日发布上限

## 9.4 标准书籍模块

字段：

- ISBN-10、ISBN-13
- 书名、作者、出版社、版次
- 定价、封面、分类、简介

支持 ISBN 扫码、手动输入、书名搜索、用户补充、管理员纠错和课程教材关联。

## 9.5 供给发布模块

第一阶段只开放商品出售。

支持草稿、发布、编辑、下架、售出、图片、标签、面交地点、价格、库存和自动匹配求购。

## 9.6 需求发布模块

需求类型包括求购物品、即时任务、技能需求和学习需求。

公共字段：

- 标题、描述、分类
- 学校、校区
- 预算、截止时间
- 地点、成交机制
- 可见范围、状态

## 9.7 响应与报价模块

响应类型：

```text
QUOTE
OFFER_ITEM
ACCEPT_FIXED_PRICE
APPLY_SERVICE
```

响应包含响应者、需求、报价、描述、预计完成时间、相关商品、附件和状态。

响应状态：

```text
PENDING
SELECTED
REJECTED
WITHDRAWN
EXPIRED
```

## 9.8 抢单模块

必须实现并发安全。

抢单逻辑：

1. 校验用户权限。
2. 校验需求是否可抢。
3. 校验用户是否满足条件。
4. 数据库事务锁定需求。
5. 创建订单。
6. 更新需求状态。
7. 写入状态日志。
8. 通知双方。

推荐使用 PostgreSQL 行锁、乐观锁、唯一约束和幂等键。

## 9.9 匹配模块

### 商品求购匹配权重示例

- ISBN 完全一致：100
- 标题高相似：50
- 分类一致：30
- 同学校：30
- 同校区：20
- 价格符合预算：20
- 成色符合：15
- 已认证卖家：10
- 高信用：10
- 发布时间较新：5

### 跑腿任务匹配权重示例

- 同校区：40
- 服务区域匹配：30
- 时间匹配：30
- 当前在线：15
- 距离较近：15
- 完成率高：15
- 取消率低：10
- 无冲突订单：10

匹配结果保存分数、原因、通知状态和查看状态。

## 9.10 会话与消息模块

支持商品会话、需求会话、订单会话、文字、图片、系统消息、未读数、快捷回复、举报和拉黑。

第一阶段使用 REST API 与轮询，后续升级 WebSocket。

## 9.11 订单模块

统一订单主体 + 业务扩展表。

订单类型：

```text
GOODS_TRADE
WANTED_GOODS_TRADE
ERRAND_ORDER
SKILL_SERVICE
```

公共字段包括订单号、类型、需求、供给、响应、双方用户、学校、校区、金额、状态、截止时间、完成时间、取消原因和争议状态。

## 9.12 评价模块

仅完成订单的双方可以评价。

评价维度：

- 综合评分
- 描述准确度
- 沟通效率
- 准时程度
- 履约质量
- 文字评价

## 9.13 举报、申诉和风控模块

举报对象包括用户、商品、需求、响应、消息、订单和评价。

处理结果包括不成立、警告、下架、限制发布、限制接单、临时封禁、永久封禁和订单争议处理。

## 9.14 通知模块

支持新报价、新响应、抢单结果、响应选中、新消息、新匹配、订单变化、截止提醒、举报结果和审核结果。

第一阶段使用站内通知和微信订阅消息。

## 9.15 管理后台

包括用户、认证、学校、校区、分类、商品、需求、响应、订单、举报、申诉、风控、敏感词、课程教材、面交地点、快递站、运营数据、审计日志和系统配置。

---

# 10. 状态机设计

## 10.1 供给状态

```text
DRAFT
PENDING_REVIEW
PUBLISHED
RESERVED
SOLD
OFF_SHELF
REJECTED
EXPIRED
```

## 10.2 需求状态

```text
DRAFT
PENDING_REVIEW
OPEN
MATCHING
RESPONDED
SELECTED
IN_PROGRESS
COMPLETED
CANCELLED
EXPIRED
REJECTED
DISPUTED
```

## 10.3 响应状态

```text
PENDING
SELECTED
REJECTED
WITHDRAWN
EXPIRED
```

## 10.4 商品订单状态

```text
PENDING_CONFIRMATION
CONFIRMED
MEETING_SCHEDULED
COMPLETED
CANCELLED_BY_BUYER
CANCELLED_BY_SELLER
EXPIRED
DISPUTED
```

## 10.5 跑腿订单状态

```text
OPEN
LOCKED
ACCEPTED
PICKUP_PENDING
PICKED_UP
DELIVERY_PENDING
DELIVERED
COMPLETED
CANCELLED
EXPIRED
DISPUTED
```

所有状态变化必须写入 `order_status_history` 或对应状态历史表。

---

# 11. 技术架构

## 11.1 推荐技术栈

### 小程序端

- uni-app
- Vue 3
- TypeScript
- Pinia
- Vite
- TDesign MiniProgram 或 uni-ui

### 管理后台

- Vue 3
- TypeScript
- Vite
- Vue Router
- Pinia
- Element Plus
- Axios

### 后端

- Python 3.12
- FastAPI
- SQLAlchemy 2
- Pydantic 2
- Alembic
- Uvicorn
- PostgreSQL
- Redis
- Celery 或 RQ

### 文件存储

开发使用 MinIO，生产使用腾讯云 COS 或阿里云 OSS。

### 测试与质量

- Pytest、HTTPX、Factory Boy
- Vitest、Playwright
- Ruff、Black、MyPy
- ESLint、Prettier、TypeScript strict

### 部署

- Docker
- Docker Compose
- Nginx
- HTTPS
- Linux 云服务器

## 11.2 架构原则

- 模块化单体
- 前后端分离
- PostgreSQL 为主要事实来源
- Redis 用于缓存、限流、幂等和任务队列
- 搜索优先 PostgreSQL
- 文件直接上传对象存储
- 后端统一鉴权
- 所有业务状态由后端控制
- 所有管理操作有审计日志
- 第一阶段不使用微服务、Kafka 和复杂搜索集群

---

# 12. 推荐项目目录

```text
campuslink/
├── README.md
├── .env.example
├── docker-compose.yml
├── docs/
│   ├── product-requirements.md
│   ├── architecture.md
│   ├── database-design.md
│   ├── api-design.md
│   ├── state-machines.md
│   ├── security.md
│   ├── deployment.md
│   ├── testing.md
│   └── operations.md
├── backend/
│   ├── pyproject.toml
│   ├── Dockerfile
│   ├── alembic.ini
│   ├── alembic/
│   ├── app/
│   │   ├── main.py
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── api/
│   │   ├── services/
│   │   ├── repositories/
│   │   ├── tasks/
│   │   ├── integrations/
│   │   ├── permissions/
│   │   └── utils/
│   └── tests/
├── miniprogram/
│   ├── package.json
│   └── src/
├── admin-web/
│   ├── package.json
│   └── src/
└── scripts/
    ├── seed_demo_data.py
    ├── create_admin.py
    ├── backup_database.sh
    └── restore_database.sh
```

---

# 13. 数据库设计

## 13.1 users

```text
id
wechat_openid
unionid
nickname
avatar_url
phone
email
school_id
campus_id
college_id
major_id
enrollment_year
role
status
verification_status
credit_score
average_rating
completed_order_count
cancelled_order_count
created_at
updated_at
last_login_at
deleted_at
```

## 13.2 user_verifications

```text
id
user_id
verification_type
school_email
document_url
status
reviewer_id
review_note
submitted_at
reviewed_at
created_at
updated_at
```

## 13.3 schools / campuses / colleges / majors

分别保存学校、校区、学院和专业信息，并包含状态、创建时间和更新时间。

## 13.4 categories

```text
id
parent_id
code
name
icon
market_type
transaction_mode
risk_level
requires_review
requires_extra_verification
max_amount
daily_publish_limit
status
created_at
updated_at
```

## 13.5 books

```text
id
isbn10
isbn13
title
subtitle
author
publisher
edition
publish_date
original_price
cover_url
category
description
verification_status
created_by
created_at
updated_at
```

## 13.6 courses / course_books

保存课程、专业、教师名称、教材、学年、学期、关系类型、审核状态和最近确认时间。

## 13.7 supplies

```text
id
supplier_id
supply_type
category_id
school_id
campus_id
title
description
price
status
visibility
published_at
expired_at
created_at
updated_at
```

## 13.8 goods_supply_details

```text
id
supply_id
book_id
brand
model
condition
original_price
quantity
has_notes
has_missing_parts
has_damage
available_time_description
```

## 13.9 supply_images

```text
id
supply_id
image_url
sort_order
image_type
created_at
```

## 13.10 demands

```text
id
requester_id
demand_type
category_id
school_id
campus_id
title
description
budget_min
budget_max
transaction_mode
status
deadline_at
visibility
selected_response_id
version
created_at
updated_at
published_at
completed_at
cancelled_at
```

## 13.11 wanted_goods_details

```text
id
demand_id
book_id
brand
model
minimum_condition
maximum_price
quantity
accept_alternative
```

## 13.12 errand_details

```text
id
demand_id
errand_type
pickup_station_id
pickup_zone
delivery_zone
weight_level
size_level
requires_upstairs
reward_amount
latest_pickup_at
latest_delivery_at
proof_required
restricted_item_confirmed
```

## 13.13 responses

```text
id
demand_id
responder_id
response_type
supply_id
quoted_price
description
estimated_completion_at
status
created_at
updated_at
selected_at
withdrawn_at
```

## 13.14 orders

```text
id
order_number
order_type
demand_id
supply_id
response_id
requester_id
provider_id
school_id
campus_id
amount
platform_fee
status
deadline_at
accepted_at
completed_at
cancelled_at
cancelled_by
cancel_reason
dispute_status
created_at
updated_at
version
```

## 13.15 goods_order_details

```text
id
order_id
pickup_point_id
scheduled_at
buyer_note
seller_note
```

## 13.16 errand_order_details

```text
id
order_id
pickup_station_id
delivery_zone
pickup_code_encrypted
pickup_proof_url
delivery_proof_url
picked_up_at
delivered_at
```

## 13.17 order_status_history

```text
id
order_id
from_status
to_status
operator_id
reason
metadata
created_at
```

## 13.18 conversations / conversation_members / messages

保存上下文类型、上下文 ID、会话成员、最后已读消息、消息类型、内容、附件和时间。

## 13.19 reviews

```text
id
order_id
reviewer_id
reviewee_id
rating
description_accuracy
communication_rating
punctuality_rating
fulfillment_rating
content
is_anonymous
status
created_at
updated_at
```

## 13.20 reports

```text
id
reporter_id
target_type
target_id
reason
description
evidence_urls
status
handler_id
resolution
created_at
handled_at
updated_at
```

## 13.21 pickup_points / express_stations

保存校区、名称、位置、开放时间、是否允许代取和状态。

## 13.22 matching_results

```text
id
source_type
source_id
target_type
target_id
score
reasons
notified
created_at
viewed_at
```

## 13.23 audit_logs

```text
id
operator_id
action
target_type
target_id
before_data
after_data
ip_address
user_agent
created_at
```

## 13.24 analytics_events

```text
id
user_id
anonymous_id
event_name
properties
created_at
```

---

# 14. API 设计

统一前缀：

```text
/api/v1
```

统一响应：

```json
{
  "success": true,
  "data": {},
  "message": "ok",
  "request_id": "uuid"
}
```

## 14.1 认证

```text
POST /auth/wechat-login
POST /auth/dev-login
POST /auth/refresh
POST /auth/logout
GET  /auth/me
```

## 14.2 用户与认证

```text
GET    /users/me
PATCH  /users/me
GET    /users/{user_id}
GET    /users/{user_id}/reviews
POST   /users/{user_id}/block
DELETE /users/{user_id}/block

POST /verifications
GET  /verifications/me
POST /verifications/email/send-code
POST /verifications/email/confirm
```

## 14.3 学校与分类

```text
GET /schools
GET /schools/{id}/campuses
GET /schools/{id}/colleges
GET /campuses/{id}/pickup-points
GET /campuses/{id}/express-stations
GET /categories
GET /categories/{id}
```

## 14.4 书籍

```text
GET  /books/search
GET  /books/isbn/{isbn}
GET  /books/{id}
POST /books/submissions
```

## 14.5 供给

```text
GET    /supplies
POST   /supplies
GET    /supplies/{id}
PATCH  /supplies/{id}
DELETE /supplies/{id}
POST   /supplies/{id}/publish
POST   /supplies/{id}/off-shelf
POST   /supplies/{id}/mark-sold
GET    /users/me/supplies
```

## 14.6 需求

```text
GET    /demands
POST   /demands
GET    /demands/{id}
PATCH  /demands/{id}
DELETE /demands/{id}
POST   /demands/{id}/publish
POST   /demands/{id}/cancel
GET    /users/me/demands
```

## 14.7 响应、报价和抢单

```text
GET  /demands/{id}/responses
POST /demands/{id}/responses
GET  /responses/{id}
POST /responses/{id}/withdraw
POST /responses/{id}/select
POST /responses/{id}/reject
POST /demands/{id}/claim
```

抢单接口必须支持 `Idempotency-Key`。

## 14.8 匹配

```text
GET  /demands/{id}/matches
GET  /supplies/{id}/matches
POST /matching/recalculate
```

## 14.9 会话

```text
GET  /conversations
POST /conversations
GET  /conversations/{id}/messages
POST /conversations/{id}/messages
POST /conversations/{id}/read
```

## 14.10 订单

```text
GET  /orders/{id}
GET  /users/me/orders
POST /orders/{id}/accept
POST /orders/{id}/reject
POST /orders/{id}/cancel
POST /orders/{id}/reschedule
POST /orders/{id}/confirm-pickup
POST /orders/{id}/confirm-delivery
POST /orders/{id}/confirm-completion
POST /orders/{id}/dispute
```

## 14.11 取件码

```text
POST   /orders/{id}/pickup-code
GET    /orders/{id}/pickup-code
DELETE /orders/{id}/pickup-code
```

要求加密存储、仅订单双方可访问、按订单阶段展示，并在订单结束后清理。

## 14.12 评价、举报和通知

```text
POST /orders/{id}/reviews
GET  /users/{id}/reviews
POST /reports
GET  /users/me/reports
GET  /notifications
POST /notifications/read-all
POST /notifications/{id}/read
```

---

# 15. 并发与一致性

## 15.1 抢单一致性

必须防止两人同时抢到同一个任务。

推荐流程：

1. 开启数据库事务。
2. 对需求行执行 `SELECT ... FOR UPDATE`。
3. 校验状态仍为 OPEN。
4. 创建唯一订单。
5. 更新需求状态。
6. 提交事务。

同时添加每个需求只能存在一个有效订单的唯一约束。

## 15.2 响应选择一致性

买家选择报价时：

- 只能选择一个响应
- 其他响应自动变为 REJECTED
- 创建订单
- 需求进入 SELECTED
- 关联供给进入 RESERVED

## 15.3 幂等

以下接口必须支持幂等：

- 抢单
- 选择响应
- 创建订单
- 确认完成
- 取消订单
- 上传取件码
- 评价

## 15.4 乐观锁

orders 和 demands 使用 `version` 字段，更新时校验版本。

---

# 16. 搜索与匹配

搜索支持标题、描述、ISBN、书名、作者、品牌、型号、分类、学校、校区、课程、价格、发布时间和状态。

第一阶段使用 PostgreSQL B-tree、GIN、trigram 和 ISBN 精确匹配。

匹配在新供给、新需求、需求更新、供给降价、手动刷新和定时任务时触发。

前端必须展示匹配原因，例如 ISBN 一致、同校区、价格符合预算、成色符合、服务者在线或履约率高。

---

# 17. 风控与治理

## 17.1 认证要求

只有 VERIFIED 用户可以发布、报价、抢单、创建订单、查看取件码和评价。

## 17.2 发布限制

按分类配置每日发布数、每日抢单数、最大金额、最大同时订单数、是否审核和是否额外认证。

## 17.3 敏感词

必须拦截代课、代考、代写、替考、论文代写、查重规避、泄题、原题、内部答案、作弊、账号买卖、非法物品、危险品、烟酒和药物等内容。

策略支持直接禁止、人工审核、提醒修改和记录风险事件。

## 17.4 取快递风险控制

- 禁止贵重物品、证件、现金、药品、危险品和明显超重物品
- 必须选择重量等级
- 必须确认快递站允许代取
- 取件码加密
- 仅订单双方可见
- 服务者必须认证
- 同时进行订单数量受限
- 上传取件和送达凭证
- 提供争议入口

## 17.5 违规处理

处罚级别：

1. 提醒
2. 警告
3. 下架
4. 限制发布
5. 限制抢单
6. 限制消息
7. 临时封禁
8. 永久封禁

所有处罚允许申诉。

---

# 18. 隐私与安全

## 18.1 最小必要

不收集家庭住址、精确宿舍房间号、身份证号码、长期实时位置和与交易无关的信息。

## 18.2 认证资料

- 使用私有对象存储
- 仅授权管理员访问
- 审核后按策略删除
- 对外只展示已认证
- 不向普通用户展示原件

## 18.3 取件码

- 服务端加密
- 不保存明文
- 只有订单双方可见
- 访问写日志
- 订单结束后自动清理

## 18.4 接口安全

- JWT 与 Refresh Token 轮换
- RBAC
- 限流
- 参数校验
- SQL 参数化
- CORS 白名单
- 防越权
- 防重复提交
- 防伪造状态
- 防批量爬取

## 18.5 图片安全

限制格式和大小、删除 EXIF、压缩、签名上传，并将认证材料存入独立私有桶。

---

# 19. 页面设计

## 首页

- 搜索框
- 我要卖
- 我要买
- 我要找人做
- 我可以接单
- 同校最新商品
- 同校最新需求
- 教材专区
- 取快递任务
- 我的匹配
- 风险提示

## 发布中心

第一阶段提供发布商品、发布求购和发布任务，隐藏“可提供服务”。

## 需求详情

展示标题、分类、预算、截止时间、校区、描述、发布者信用摘要、响应数量、成交机制、响应按钮和举报按钮。

## 接单大厅

支持按校区、任务类型、截止时间、报酬和距离筛选，按即将截止、报酬、距离和发布时间排序。

## 商品市场

支持分类、搜索、筛选、求购入口、同校优先、同校区优先和 ISBN 搜索。

## 消息

包括会话、系统通知、报价通知、匹配通知和订单通知。

## 订单

包括我发布的、我接的、进行中、待确认、已完成、已取消和争议中。

## 个人中心

包括认证、供给、需求、响应、订单、收藏、评价、举报、黑名单、协议、隐私和注销。

---

# 20. 运营数据

北极星指标：

> 每周成功完成的校园交易和任务订单数量。

核心事件：

```text
user_registered
verification_submitted
verification_approved
supply_created
supply_published
demand_created
demand_published
response_created
response_selected
task_claimed
match_generated
match_viewed
conversation_started
message_sent
order_created
order_accepted
order_completed
order_cancelled
review_submitted
report_submitted
```

关键指标：

- 活跃卖家、有效供给、供给成交率
- 新增需求、平均响应数量、首次响应时间、需求成交率
- 抢单时间、准时完成率、取消率、争议率
- 匹配查看率、点击率、响应率、成交率
- 次日、7 日和 30 日留存
- 再次发布、再次接单和再次成交率

---

# 21. 测试计划

## 单元测试

覆盖权限、认证、分类限制、敏感词、状态机、响应选择、抢单并发、取件码权限、匹配分、评价资格、举报、幂等和乐观锁。

## 集成测试

至少覆盖：

1. 未认证用户无法发布。
2. 认证用户可以发布教材。
3. 买家可以发布教材求购。
4. 卖家可以提交报价。
5. 买家只能选择一个报价。
6. 选择报价后创建订单。
7. 供给进入 RESERVED。
8. 交易完成后供给变为 SOLD。
9. 取快递任务可以被抢单。
10. 两个用户同时抢单时只有一个成功。
11. 未授权用户不能查看取件码。
12. 订单完成后双方可以评价。
13. 非订单参与者不能评价。
14. 违规关键词无法发布。
15. 管理员可以处理举报。
16. 所有管理操作写入审计日志。

## 端到端测试

- 教材出售完整流程
- 教材求购完整流程
- 取快递完整流程
- 并发抢单
- 违规需求拦截
- 争议处理

---

# 22. 性能目标

MVP 阶段：

- 普通列表接口 P95 小于 500ms
- 详情接口 P95 小于 400ms
- 搜索接口 P95 小于 800ms
- 抢单接口 P95 小于 500ms
- 图片不经过后端中转
- 支持 1000 名注册用户
- 支持 10000 条供给和需求
- 支持 100 名用户同时在线浏览
- 抢单并发必须保证一致性
- 数据库每日自动备份

---

# 23. 开发与生产环境

Docker Compose 包含：

```text
backend
postgres
redis
minio
worker
admin-web
```

开发启动：

```bash
docker compose up -d
```

默认地址：

```text
Backend: http://localhost:8000
Swagger: http://localhost:8000/docs
Admin: http://localhost:5173
MinIO: http://localhost:9001
```

必须提供 `.env.example`、迁移命令、创建管理员命令、演示数据命令、测试命令、清理命令和备份恢复命令。

试点生产配置建议：

- 2—4 核 CPU
- 4—8GB 内存
- Ubuntu LTS
- Docker
- Nginx
- HTTPS
- PostgreSQL、Redis、Worker、对象存储和管理后台

备份要求：

- 每日数据库备份
- 保留至少 7 天
- 每周长期备份
- 每月恢复测试
- 认证材料独立策略

---

# 24. 分阶段开发计划

## 阶段 0：需求验证

- 访谈 20 名学生
- 收集 100 本真实教材
- 收集 20 条真实求购
- 收集 20 条真实取快递需求
- 确认快递站代取规则
- 明确面交地点
- 准备演示数据

## 阶段 1：工程基础

- Monorepo
- Docker Compose
- FastAPI
- PostgreSQL
- Redis
- Alembic
- 统一响应、异常和日志
- 健康检查
- 小程序和后台骨架
- CI

## 阶段 2：身份与校园

- 微信登录
- 模拟登录
- 用户资料
- 学校和校区
- 校园认证
- 权限和后台审核

## 阶段 3：教材和商品供给

- ISBN
- 标准书籍
- 商品发布
- 图片上传
- 商品编辑、搜索和详情

## 阶段 4：需求与报价

- 求购发布
- 需求详情
- 响应
- 多人报价
- 买家选择
- 规则匹配
- 通知

## 阶段 5：订单与面交

- 商品交易订单
- 状态机
- 面交地点
- 取消、完成和评价

## 阶段 6：取快递任务

- 快递站
- 任务发布
- 抢单
- 并发控制
- 取件码
- 凭证
- 完成和评价

## 阶段 7：举报和风控

- 敏感词
- 违规分类
- 举报
- 申诉
- 用户限制
- 审计日志
- 风控后台

## 阶段 8：测试与上线

- 全量测试
- 安全与性能检查
- 真实数据导入
- HTTPS
- 小程序配置
- 灰度发布
- 运营监控

---

# 25. 功能优先级

## P0

登录、认证、学校校区、商品发布、ISBN、求购、报价、报价选择、搜索、匹配、会话、商品订单、取快递、抢单、订单状态机、评价、举报、管理后台和审计日志。

## P1

微信订阅消息、课程教材关系、收藏、降价提醒、取件码加密、凭证上传、信用摘要、限流和运营埋点。

## P2

WebSocket、行为排序、智能匹配、技能服务、合规学习资源、校内代取外卖、批量发布和毕业清仓。

## P3

平台支付、分账、服务费、保证金、商家入驻、多校、校园代理、配送调度和 AI 语义匹配。

---

# 26. MVP 验收标准

## 工程验收

- Docker Compose 可启动完整环境。
- 空数据库可完成迁移。
- README 可指导新开发者启动。
- Swagger 完整。
- 核心接口有测试。
- 环境变量未写死。
- 前后端和后台可通信。
- 管理操作有审计日志。

## 功能验收

- 用户可以登录并认证。
- 认证用户可以发布教材。
- 买家可以发布求购。
- 卖家可以报价。
- 买家可以选择报价。
- 系统可以生成匹配。
- 双方可以发消息。
- 可以创建商品订单。
- 可以发布取快递任务。
- 服务者可以抢单。
- 并发抢单只有一人成功。
- 取件码仅订单双方可见。
- 双方可以确认完成。
- 双方可以评价。
- 用户可以举报。
- 管理员可以处理举报。

## 业务验收

试点目标：

- 100 名认证用户
- 200 条有效供给
- 50 条真实需求
- 30 笔真实完成订单
- 可统计教材求购首次响应时间
- 可统计取快递平均抢单时间
- 可统计争议率和取消率

---

# 27. 冷启动运营方案

不要全校同时上线。

建议从：

- 一个学院
- 两个相邻年级
- 一个主要快递站
- 一个校区
- 教材和取快递两个场景

上线前准备：

- 200 本真实教材
- 30 条求购
- 10 个面交地点
- 3 个快递站
- 50 名认证测试用户

第一阶段免费发布和免费交易，不使用现金补贴，不追求注册量，重点追踪真实完成订单。

---

# 28. 商业化路线

第一阶段：

- 免费发布
- 免费交易
- 不抽佣
- 验证需求密度和履约闭环

第二阶段：

- 跑腿订单小额服务费
- 商品置顶
- 毕业清仓服务
- 校园代售
- 验货和配送服务

第三阶段：

- 技能服务低比例抽成
- 商家会员
- 校园周边推广
- 多校代理

商业化原则：

> 平台必须先提供真实价值，再收费；不得采用高额信息费、虚假兼职费、强制入群费或未成交先收费模式。

---

# 29. Agent 第一轮执行任务

第一轮只完成工程骨架。

必须完成：

1. 创建完整目录结构。
2. 生成根目录 README。
3. 生成 `.env.example`。
4. 生成 Docker Compose。
5. 创建 FastAPI 后端。
6. 配置 PostgreSQL 和 Redis。
7. 配置 Alembic。
8. 创建统一响应、异常和日志。
9. 创建 `/health`。
10. 创建开发环境模拟登录。
11. 创建 users、schools、campuses、categories 基础模型。
12. 创建小程序骨架。
13. 创建管理后台骨架。
14. 创建演示数据脚本。
15. 创建基础自动化测试。
16. 确保一条命令可以启动。

第一轮交付必须输出：

- 完整目录树
- 完整文件
- 启动命令
- 测试命令
- 已完成内容
- 未完成内容
- 下一轮任务

---

# 30. Agent 后续开发顺序

严格按照以下顺序：

```text
工程基础
→ 用户与校园
→ 校园认证
→ 分类与规则
→ 标准书籍
→ 商品供给
→ 求购需求
→ 报价响应
→ 匹配
→ 消息
→ 商品订单
→ 取快递任务
→ 抢单并发
→ 评价
→ 举报与申诉
→ 管理后台
→ 测试
→ 部署
```

禁止在核心流程完成前开发 AI 推荐、支付、积分、社交、直播、多校、商家餐饮和复杂技能市场。

---

# 31. 项目最终成功标准

技术成功：

- 项目可以真实部署。
- 用户可以真实注册和认证。
- 双向发布机制真实可用。
- 报价、抢单和匹配真实可用。
- 订单状态一致。
- 风控和举报可用。
- 管理后台可用。

业务成功：

- 买家发布需求后可以快速获得响应。
- 卖家可以主动发现真实买家。
- 取快递任务可以被可靠完成。
- 用户愿意再次使用。
- 平台能积累可复用的身份、信用和匹配数据。

项目核心判断标准：

> 在一个学校、一个校区和一个具体品类中，用户发布需求后，能否在足够短的时间内找到可信响应者，并顺利完成交易或服务。

---

# 32. 最终产品原则

1. 双向发布，而不是只允许卖家发布。
2. 按场景选择抢单、报价或推荐，不强行统一。
3. 先做教材和取快递，不同时上线所有校园服务。
4. 先使用规则匹配，再积累数据做智能匹配。
5. 平台核心不是界面，而是身份、规则、信用、匹配和履约。
6. 所有学术违规和校园纪律违规服务永久禁止。
7. 第一阶段优先验证真实成交，而不是追求注册量。
8. 平台商业化必须建立在真实服务价值上。
