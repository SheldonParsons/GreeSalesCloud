# 需求 73111：【格销通】定价单

## 当前状态

- 阶段：待澄清
- 最后更新：2026-12-01
- 涉及系统：格销通（独立新系统；其私有统一用户管理平台与原统一用户管理平台不互通）
- 版本与发版日期：尚未确定，待后续补充（原型静态导出时间戳为 `2026-11-27`，页面页签标 `26-11-30 V1.0`，含至 `2026-11-26` 变更记录，不作为正式发版日期）
- 本次工作范围：建档、全量阅读摹客「定价单」19 页（P01–P19）及跨模块轻量使用场景并脱敏落盘、核查知识库、输出结构化需求分析与一次性集中澄清清单（不编写正式 Mind 用例、不登录/操作 QA、不写入知识库）。

## 来源与范围

- 原始需求和原型：
  - 摹客主入口：[定价单介绍（含左侧「定价单 (19)」）](https://ued.gree.com:6060/run/prototype/k0kJHlIjamQ/AOAlmMcQT1/oEhsmcBsrde?cps=expand&ha=1&isShare=false&sr=collapse)
  - 底层静态资源：`/s3/preview/2026-11-27/fc44994e-d6ae-4294-be0a-bf6c0f15da64/*.html`（已全量提取脱敏落盘至 [sources/](sources/README.md)）
  - 演示页面：`https://sales-platform-demo.pages.dev/hub#proto`（前端 UI 仍严禁用于 QA 页面采样或用例操作依据；用户于 `2026-12-01` 确认其内嵌红点需求说明、本页需求与 `26-10`/`26-11` 总需求为有效需求补充，已全量提取归档至 [demo-site-specs-20261201.md](sources/demo-site-specs-20261201.md)）
- 业务目标：在格销通「财务中心」建设定价单全生命周期（关联方 / 非关联方双场景新建、物料明细/列表批量导入、审批中心多节点定价审批、列表查询/自定义列/导出、启用/禁用、驳回修改、生成报价单及 8 页签详情查看、操作日志留痕），为下游报价单提供销售指导价、客户、物料、数量及有效期五维收窄能力。
- 本期范围与排除项：
  - **纳入**：摹客「定价单」全部 19 页（P01–P19）及在其他模块（需求总结 X01、审批中心 X02/X03、定价单操作日志 X07、报价单关联 Q01–Q22）中的轻量使用场景。
  - **排除/模板残留**：「成本核价单」菜单远期规划（1.0/1.1 不建菜单，仅预留「价格基准单编号」）；各页默认隐藏的 `MVP` 动态面板（「项目登录页面新增批量删除设备清单按钮（需求序号96）」）为原型模板残留，非本期需求；`详情-文件` 底部「同步/批量下载」本期暂无功能。
- 相关既有规则（知识库核查状态）：
  - 2026-12-01 已通过 `asynctest-kb`（`get_knowledge_overview`）实查确认两项目身份及现行状态：
    - `格销通`：稳定项目 ID `37`，`item_count = 0`，`initialized = false`，`has_more = false`（当前无现行知识条目）。
    - `统一用户管理平台-新`：稳定项目 ID `38`，`item_count = 0`，`initialized = false`，`has_more = false`（当前无现行知识条目）。
  - 当前 MCP 加载状态：`asynctest-kb`、`asynctest-mind`、`nexofolio` 均已就绪；`chrome-devtools-headless` 暂未出现在当前会话 MCP 清单中（本阶段不操作 QA，待进入 QA 采样阶段前在 Antigravity 左侧 **Skills & Customizations → MCP Servers** 核对/刷新即可）。
- QA 环境登记（本阶段不登录、不操作）：
  - 格销通 QA：`http://gso-frontend.gso-qa/login`（用户反馈定价单页面当前仍 404，尚未开发完）
  - 格销通私有统一用户管理平台 QA：`http://gso-rms-frontend.gso-qa/login`
  - 账号引用：用户名 `sheldon`（明文口令不写入仓库；后续进入 QA 阶段时通过本机 `0600` 凭据文件配合 `qa-token.mjs` 的 `qa.gso` / `qa.gso_rms` 参数获取 Token）。

## 已确认结论与待确认问题

> 原型与演示站内嵌需求已合并整理入 [analysis.md](analysis.md)；原 9 组问题（`Q01–Q09`）经演示站红点/总需求闭环约三分之二，剩余 7 项真正待确认问题集中见 [confirmation-list.md](confirmation-list.md)。

| 编号 | 规则或问题 | 状态 | 来源 / 确认人及时间 | 对用例的影响 |
| --- | --- | --- | --- | --- |
| C01 | 负责「定价单」全部 19 页（P01–P19）并关注跨模块轻量使用场景 | 已确认 | 用户，2026-12-01 | 确定完整测试覆盖边界与跨模块联动场景范围 |
| C02 | 演示页面（`sales-platform-demo.pages.dev`）内嵌红点与页面需求说明纳入需求分析；但演示 UI 实现严禁用于 QA 页面采样或用例操作依据 | 已确认 | 用户，2026-12-01 | 补全大量业务规则；UI 交互与采样仍以真实 QA 为准 |
| C03 | P02 两份腾讯文档（地区简称表、定价明细 31 列导出样例）已补充归档；仅运行时 Excel 导入模板暂待部署后下载 | 部分补齐 | 用户提供，2026-12-01；见 [external-docs-20261201.md](sources/external-docs-20261201.md) | 单号地区简称（KB/XY 6 家公司 + GL 兜底）及导出 31 列校验依据已齐备；导入模板列待部署后核对 |
| C04 | AsyncTest KB「格销通」（ID `37`）与「统一用户管理平台-新」（ID `38`）现行规则均为空（`item_count=0`，`initialized=false`） | 已核实 | `asynctest-kb` 实查，2026-12-01 | 暂无历史既定规则约束，首版规则以原型、演示站需求说明及本次澄清为准 |
| C05 | 演示站内嵌 20 条定价单红点说明、列表/新建/详情页需求及日志/审批/报价联动总需求已全量归档并闭环原 Q01–Q09 中 16 项子问题（含无衍生单、税率 `0.01~99.99`、固定 RMB、禁用置灰、驳回删草稿/禁改样机、无编码可多次补码且挂报价禁改、双账套外部单号/基准单号、操作日志 6 类动作等） | 已归档 | [demo-site-specs-20261201.md](sources/demo-site-specs-20261201.md)，2026-12-01 | 大幅明确双账套/双场景、总公司并集禁提、客户/产品弹窗范围与生命周期用例依据 |
| 待澄清 1 | 申请单价小数位数是 **2 位**还是 **6 位** | 待澄清 | [confirmation-list.md](confirmation-list.md) | 决定单价输入/导入数值边界用例 |
| 待澄清 2 | 详情价格清单底部合计：按行单价直接加总，还是按「有数量行 × 批复单价」 | 待澄清 | [confirmation-list.md](confirmation-list.md) | 决定详情价格清单表尾合计计算断言 |
| 待澄清 3 | 新建批量导入遇重复物料按「报错拦截」还是「覆盖替换」；列表导入本期是否支持非关联方无编码 | 待澄清 | [confirmation-list.md](confirmation-list.md) | 决定 P04/P06 导入异常与覆盖用例 |
| 待澄清 4 | 下游报价单被「禁用」或审批中「撤回」时，占用的定价单数量是否释放 | 待澄清 | [confirmation-list.md](confirmation-list.md) | 决定跨模块数量占用/释放边界用例 |
| 待澄清 5 | 同节点会签「前一人填价、后一人留空通过」时，批复价取前一人还是上一节点 | 待澄清 | [confirmation-list.md](confirmation-list.md) | 决定会签多审批人定价回写用例 |
| 待澄清 6 | 保存草稿校验松紧（空物料行能否保存）及删除无单号草稿的操作日志单号记法 | 待澄清 | [confirmation-list.md](confirmation-list.md) | 决定草稿保存与操作日志留痕用例 |
| 待澄清 7 | 6 项小边界（无价格权限导出删列/空列、联动账期详情显隐、编辑基准单状态限制、节点缺人 admin 兜底、客户弹窗国内限制与样机否漏斗、价格清单搜索框个数） | 待澄清 | [confirmation-list.md](confirmation-list.md) | 决定权限/字段/弹窗边角细节用例 |

## 产物入口

- 来源索引：[sources/README.md](sources/README.md)
  - [第 1 批摘录（P01–P02）](sources/prototype-text/batch1-overview-and-list.md)
  - [第 2 批摘录（P03–P06）](sources/prototype-text/batch2-create-and-import.md)
  - [第 3 批摘录（P07–P10）](sources/prototype-text/batch3-lifecycle-and-downstream.md)
  - [第 4 批摘录（P11–P19）](sources/prototype-text/batch4-detail-and-tabs.md)
  - [跨模块轻量关联摘录（X01–X03/X07/Q01–Q22）](sources/prototype-text/cross-module-references.md)
  - [外部腾讯文档补充摘录（地区简称与导出 31 列样例）](sources/external-docs-20261201.md)
  - [演示站内嵌需求说明补充摘录（红点 + 本页 + 总需求）](sources/demo-site-specs-20261201.md)
- 需求分析：[analysis.md](analysis.md)（含 19 页读取覆盖表与跨页冲突清单 D01–D10）
- 集中澄清清单：[confirmation-list.md](confirmation-list.md)（精简后 7 项待确认 + 原 Q01–Q09 已闭环留痕）
- 用例：尚未编写（停点限制，待澄清与版本信息补充后按 `context/test-cases.md` v1.2 编写）
- 执行：未执行（QA 定价单当前 404，本阶段未授权登录或操作 QA）
- 缺陷：暂无
- 知识同步：未同步（已完成只读核查，确认项目 ID 分别为 `37` / `38` 且均为空库；本阶段未授权写入）

## 阶段结论与下一步

- **本阶段完成**：
  1. 在 `requirements/73111/` 完成建档；
  2. 完成摹客「定价单」全部 19 页（P01–P19）及跨模块关联页精读脱敏落盘，并补充归档 2 份 P02 腾讯文档；
  3. 按用户补充指示，全量提取演示站内嵌 20 条定价单红点说明、列表/新建/详情本页需求与 `26-10`/`26-11` 总需求（最新至 `2026-11-25`），闭环了原澄清清单中的 16 项子问题；
  4. 已通过 `asynctest-kb` 核实「格销通」（ID `37`）与「统一用户管理平台-新」（ID `38`）身份，当前均为空库（`item_count=0`，`initialized=false`）；
  5. 更新结构化需求分析（含 D01–D10 解决状态）与精简后的 7 项待确认清单。
- **未完成 / 阻塞**：
  1. P04/P06 运行时 Excel 导入模板无法从静态原型直读（QA 定价单当前仍 404）；
  2. 版本号、发版日期及精简后的 7 项业务待确认问题待用户/产品澄清；
  3. `chrome-devtools-headless` 暂未出现在当前会话 MCP 清单中（不影响本阶段，进入 QA 页面采样前再核对/刷新）。
- **下一步**：
  1. 用户针对 [confirmation-list.md](confirmation-list.md) 剩余 7 个问题答复确认（或转产品确认），并补充版本号与发版日期（如有）；
  2. 待澄清闭环并获用户授权后，通过已就绪的 `asynctest-mind` 编写正式思维导图用例（QA 定价单就绪且刷新 `chrome-devtools-headless` 后可定向采样）。

## 流程复盘

| 日期 / 阶段 | 有效做法或实际问题 | 证据入口及影响 | 建议调整 / 后续验证 |
| --- | --- | --- | --- |
| 2026-12-01 / 需求分析 | 【有效做法】通过摹客预览 API 定位底层静态 Axure HTML、`data.js` 及 SVG 内嵌位图，一次覆盖全部 19 页可见/隐藏动态面板、表格与图片；并进一步提取演示站 SPA bundle 内嵌的全部红点需求说明与总需求，直接消除了原澄清清单中约 2/3 的疑问，避免用已明文写清的问题打扰业务。 | [sources/README.md](sources/README.md)、[demo-site-specs-20261201.md](sources/demo-site-specs-20261201.md)、[confirmation-list.md](confirmation-list.md) | 后续同系列格销通需求（若有 `sales-platform-demo.pages.dev` 演示站）应区分「演示 UI（禁作采样断言）」与「内嵌红点/本页/总需求文档（需纳入需求阅读）」，在初次分析阶段即一并提取交叉核对。 |
| 2026-12-01 / 需求分析 | 【实际问题与当阶段纠正】1）初版误把延迟加载的 MCP 服务当成未加载而报阻塞，已立即通过 `call_mcp_tool` 补查完成；2）首轮严格跳过演示站导致漏读其内嵌红点需求说明，经用户指出后已全量补提并重整分析与澄清清单。 | [analysis.md](analysis.md)、[confirmation-list.md](confirmation-list.md) | 核查 MCP 须同时查 eager 与 lazy 清单；对「不可用于 UI 采样」的参考站点，仍需确认其是否承载结构化文字需求文档。 |
