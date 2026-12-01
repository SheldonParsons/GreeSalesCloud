# 需求 73111：【格销通】定价单

## 当前状态

- 阶段：待澄清
- 最后更新：2026-12-01
- 涉及系统：格销通（独立新系统；其私有统一用户管理平台与原统一用户管理平台不互通）
- 版本与发版日期：尚未确定，待后续补充（原型静态导出时间戳为 `2026-11-27`，页面页签标 `26-11-30 V1.0`，含至 `2026-11-26` 变更记录，不作为正式发版日期）
- 本次工作范围：建档、全量阅读摹客「定价单」19 页（P01–P19）及跨模块轻量使用场景并脱敏落盘、核查知识库（受限于本会话暂未加载 MCP 工具）、输出结构化需求分析与一次性集中澄清清单（不编写正式 Mind 用例、不登录/操作 QA、不写入知识库）。

## 来源与范围

- 原始需求和原型：
  - 摹客主入口：[定价单介绍（含左侧「定价单 (19)」）](https://ued.gree.com:6060/run/prototype/k0kJHlIjamQ/AOAlmMcQT1/oEhsmcBsrde?cps=expand&ha=1&isShare=false&sr=collapse)
  - 底层静态资源：`/s3/preview/2026-11-27/fc44994e-d6ae-4294-be0a-bf6c0f15da64/*.html`（已全量提取脱敏落盘至 [sources/](sources/README.md)）
  - 演示页面：`https://sales-platform-demo.pages.dev/hub#proto`（仅作背景理解，严禁用于页面采样或用例操作依据）
- 业务目标：在格销通「财务中心」建设定价单全生命周期（关联方 / 非关联方双场景新建、物料明细/列表批量导入、审批中心多节点定价审批、列表查询/自定义列/导出、启用/禁用、驳回修改、生成报价单及 8 页签详情查看、操作日志留痕），为下游报价单提供销售指导价、客户、物料、数量及有效期五维收窄能力。
- 本期范围与排除项：
  - **纳入**：摹客「定价单」全部 19 页（P01–P19）及在其他模块（需求总结 X01、审批中心 X02/X03、定价单操作日志 X07、报价单关联 Q01–Q22）中的轻量使用场景。
  - **排除/模板残留**：「成本核价单」菜单远期规划（1.0/1.1 不建菜单，仅预留「价格基准单编号」）；各页默认隐藏的 `MVP` 动态面板（「项目登录页面新增批量删除设备清单按钮（需求序号96）」）为原型模板残留，非本期需求；`详情-文件` 底部「同步/批量下载」本期暂无功能。
- 相关既有规则（知识库核查状态）：
  - 目标项目：AsyncTest 知识库「格销通」「统一用户管理平台-新」（用户已建）。
  - **当前核查状态**：本会话工具清单当前未加载 `asynctest-kb`（以及 `asynctest-mind`、`chrome-devtools-headless`、`nexofolio`）MCP 工具，暂未核验两项目稳定 ID 与现行规则条目；待用户在 MCP Servers 刷新后补查。
- QA 环境登记（本阶段不登录、不操作）：
  - 格销通 QA：`http://gso-frontend.gso-qa/login`（用户反馈定价单页面当前仍 404，尚未开发完）
  - 格销通私有统一用户管理平台 QA：`http://gso-rms-frontend.gso-qa/login`
  - 账号引用：用户名 `sheldon`（明文口令不写入仓库；后续进入 QA 阶段时通过本机 `0600` 凭据文件配合 `qa-token.mjs` 的 `qa.gso` / `qa.gso_rms` 参数获取 Token）。

## 已确认结论与待确认问题

> 原型内明确规则已整理入 [analysis.md](analysis.md)；跨页冲突、旧图未同步及 9 组真正待业务确认问题集中见 [confirmation-list.md](confirmation-list.md)。

| 编号 | 规则或问题 | 状态 | 来源 / 确认人及时间 | 对用例的影响 |
| --- | --- | --- | --- | --- |
| C01 | 负责「定价单」全部 19 页（P01–P19）并关注跨模块轻量使用场景 | 已确认 | 用户，2026-12-01 | 确定完整测试覆盖边界与跨模块联动场景范围 |
| C02 | 演示页面（`sales-platform-demo.pages.dev`）严禁用于页面采样或用例操作依据 | 已确认 | 用户，2026-12-01 | 用例操作依据以摹客原型及后续真实 QA 页面采样为准 |
| C03 | 2 个腾讯文档外链（地区简称表、定价明细导出样例）与运行时 Excel 模板当前无法直读 | 外部缺口 | 静态提取验证，2026-12-01 | 编号地区码校验与导入/导出模板列待外链授权或部署后补齐 |
| C04 | AsyncTest KB「格销通」「统一用户管理平台-新」核查暂未执行 | 工具阻塞 | 本会话工具清单核对，2026-12-01 | 需刷新 MCP Servers 后补核既有系统规则 |
| Q01 | 本期 V1.0 是否含「衍生单挂接原始定价单」及「联动账期」前端是否展示 | 待澄清 | [confirmation-list.md#q01](confirmation-list.md) | 决定新建表单字段、五维校验及详情展示用例 |
| Q02 | 非关联方·无物料编码「数量」必填性、P06 无编码导入及 P04 重复物料替换/报错口径 | 待澄清 | [confirmation-list.md#q02](confirmation-list.md) | 决定无编码创建与两处批量导入异常校验用例 |
| Q03 | 申请单价小数位数（2 位 vs 6 位）、税率下限、币种是否固定 RMB 及价格清单合计口径 | 待澄清 | [confirmation-list.md#q03](confirmation-list.md) | 决定数值边界、税率转换与详情合计验收标准 |
| Q04 | 「生成报价单」禁用/失效显隐、驳回修改无草稿/禁改样机、草稿空行、撤回及补录编码可改次数 | 待澄清 | [confirmation-list.md#q04](confirmation-list.md) | 决定列表/详情按钮状态矩阵与驳回/补录流转用例 |
| Q05 | 启用/禁用审批流配置与下游报价单禁用/撤回是否释放定价单占量 | 待澄清 | [confirmation-list.md#q05](confirmation-list.md) | 决定启停链路及跨模块额度回写用例 |
| Q06 | 「外部单号 / 外部系统编号」与「价格基准单编号」在凯邦/新元及手工新建下的展示边界 | 待澄清 | [confirmation-list.md#q06](confirmation-list.md) | 决定双账套表单及列表字段差异用例 |
| Q07 | 审批单价含税口径纠偏、会签末位通过者留空取值及审批中 `admin` 兜底权限是否移除 | 待澄清 | [confirmation-list.md#q07](confirmation-list.md) | 决定多节点/会签审批定价结果与权限用例 |
| Q08 | 无价格权限导出空列/详情合计隐藏、价格清单搜索字段、关联报价单列及编辑基准单状态限制 | 待澄清 | [confirmation-list.md#q08](confirmation-list.md) | 决定权限隔离与详情 8 页签检索/展示用例 |
| Q09 | 定价单操作日志（X07）实际动作范围与删除未提交草稿时的单号/前后值记录 | 待澄清 | [confirmation-list.md#q09](confirmation-list.md) | 决定系统日志留痕验收用例 |

## 产物入口

- 来源索引：[sources/README.md](sources/README.md)
  - [第 1 批摘录（P01–P02）](sources/prototype-text/batch1-overview-and-list.md)
  - [第 2 批摘录（P03–P06）](sources/prototype-text/batch2-create-and-import.md)
  - [第 3 批摘录（P07–P10）](sources/prototype-text/batch3-lifecycle-and-downstream.md)
  - [第 4 批摘录（P11–P19）](sources/prototype-text/batch4-detail-and-tabs.md)
  - [跨模块轻量关联摘录（X01–X03/X07/Q01–Q22）](sources/prototype-text/cross-module-references.md)
- 需求分析：[analysis.md](analysis.md)（含 19 页读取覆盖表与跨页冲突清单 D01–D10）
- 集中澄清清单：[confirmation-list.md](confirmation-list.md)（Q01–Q09）
- 用例：尚未编写（停点限制，待澄清与版本信息补充后按 `context/test-cases.md` v1.2 编写）
- 执行：未执行（QA 定价单当前 404，本阶段未授权登录或操作 QA）
- 缺陷：暂无
- 知识同步：未同步（`asynctest-kb` 未在当前会话加载，且本阶段未授权写入）

## 阶段结论与下一步

- **本阶段完成**：
  1. 在 `requirements/73111/` 完成建档；
  2. 完成摹客「定价单」全部 19 页（P01–P19）及跨模块关联页底层静态 Axure HTML、`data.js` 与全部关键内嵌图片（含 SVG 内嵌位图）的精读、脱敏与分批落盘；
  3. 输出结构化需求分析（含 19 页覆盖表与 D01–D10 跨页图文冲突清单）及 9 项业务待确认问题（Q01–Q09）。
- **未完成 / 阻塞**：
  1. AsyncTest 知识库「格销通」「统一用户管理平台-新」核查阻塞：当前会话未加载 `asynctest-kb`（及 `asynctest-mind`/`chrome-devtools-headless`/`nexofolio`）MCP 工具；
  2. P02 内 2 个腾讯文档外链及 P04/P06 运行时 Excel 导入模板无法从静态原型直读；
  3. 版本号、发版日期及 Q01–Q09 待用户/产品澄清。
- **下一步**：
  1. 用户在 MCP Servers 刷新后，授权复查 `asynctest-kb` 中「格销通」「统一用户管理平台-新」现行条目；
  2. 用户针对 [confirmation-list.md](confirmation-list.md)（Q01–Q09）一次性答复确认，并补充版本号与发版日期（如有）；
  3. 若后续授权打开外链/模板或 QA 定价单开发就绪后定向采样，再启动正式 Mind 用例编写。

## 流程复盘

| 日期 / 阶段 | 有效做法或实际问题 | 证据入口及影响 | 建议调整 / 后续验证 |
| --- | --- | --- | --- |
| 2026-12-01 / 需求分析 | 【有效做法】通过摹客预览 API 定位底层静态 Axure HTML、`data.js` 及 SVG 内嵌位图，一次覆盖全部 19 页可见/隐藏动态面板、表格与图片，避免了手动点切动态面板漏读；并通过跨模块全文检索发现了 `Q03`/`X01`/`X07` 中直接约束定价单的隐含规则（如无审批流拦截导入建单、报价单占量释放口径与日志串单）。 | [sources/README.md](sources/README.md)、[analysis.md](analysis.md) | 后续同类摹客 Axure 工程均优先用静态 HTML + `data.js` + 内嵌位图解包全量提取，并与关联模块交叉检索。 |
| 2026-12-01 / 需求分析 | 【实际问题】静态图片中包含较多由旧截图复用、文案倒挂及与近期变更日志（`11-17`~`11-26`）未同步造成的矛盾（D01–D10），且 2 份腾讯文档外链与运行时 Excel 模板无法直读；同时本次新建/刷新配置后的 MCP 服务未自动加载入当前会话工具清单，导致 `asynctest-kb` 核查在第一阶段暂阻塞。 | [analysis.md](analysis.md#三原型跨页冲突与新旧图文差异清单)、[confirmation-list.md](confirmation-list.md) | 开新会话使用新迁入 MCP 前先在 MCP Servers 刷新连接；集中澄清阶段把内部图文笔误与真实业务决策分离，待答复及补查 KB 后再进入用例设计。 |
