# 73111 来源材料索引

- 需求编号：`73111`
- 需求名称：【格销通】定价单
- 所属系统：格销通（`AOAlmMcQT1` 摹客原型工程）
- 采集时间：`2026-12-01`
- 采集方式：通过摹客预览接口定位底层只读静态 Axure HTML（路径时间戳 `2026-11-27`）与 `data.js`，全量提取 19 个「定价单」页面及跨模块关联页（需求总结、审批中心、转审/模板、定价单操作日志、报价单联动）的文字、表格、隐藏/非默认动态面板与关键内嵌图片；随后按用户 `2026-12-01` 补充指示，全量提取演示站 `https://sales-platform-demo.pages.dev/hub#proto`（`/v/26-10` → `index.js`）内嵌的红点需求说明、本页需求与 `26-10`/`26-11` 总需求（仅采信其中文字需求说明作为规则补充，不以演示页 UI 实现/BUG 作为 QA 采样或测试断言依据）。

## 1. 摘录文件清单

| 批次 / 文件 | 覆盖页面编号 | 内容范围 |
| --- | --- | --- |
| [第 1 批：总览与主入口](prototype-text/batch1-overview-and-list.md) | P01–P02 | 定价单介绍（含金字塔逻辑图）、定价单列表（入口、权限、搜索、状态机、字段、导出、价格可见控权） |
| [第 2 批：创建与导入链路](prototype-text/batch2-create-and-import.md) | P03–P06 | 新增定价单（客户/产品弹窗、无编码、行字段、草稿与校验）、新建批量导入、新建审批功能、列表导入定价单 |
| [第 3 批：生命周期与下游](prototype-text/batch3-lifecycle-and-downstream.md) | P07–P10 | 启用禁用定价单、驳回后-修改定价单、生成报价单、审批进度-通用-定价单 |
| [第 4 批：查看与详情全套](prototype-text/batch4-detail-and-tabs.md) | P11–P19 | 查看定价单主框架及 8 个详情页签（价格清单、基本信息、关联客户、修改记录、关联报价单、动态、文件、签审记录） |
| [跨模块轻量关联摘录](prototype-text/cross-module-references.md) | X01–X03、X07–X08、Q01–Q22 | 需求总结变更记录、定价单操作日志、审批中心/转审/模板动作文案、报价单挂定价单五维约束与占量回写 |
| [外部腾讯文档补充摘录](external-docs-20261201.md) | P02 两个外链 | 地区简称字母规则（6 家公司映射 + GL 兜底）、定价明细导出样例 31 列精确结构与状态空值表现 |
| [演示站内嵌需求说明补充摘录](demo-site-specs-20261201.md) | 演示站 `/pricing-orders*` 等红点与总需求 | 定价单 20 条红点说明、列表/新建/详情页面需求与 `26-10`/`26-11` 修订（至 `2026-11-25`）、操作日志/审批中心/报价单联动/文件助手统一口径 |

## 2. 19 个核心页面清单（P01–P19）

- 摹客主入口：`https://ued.gree.com:6060/run/prototype/k0kJHlIjamQ/AOAlmMcQT1/oEhsmcBsrde?cps=expand&ha=1&isShare=false&sr=collapse`

1. P01：`定价单介绍`（`oEhsmcBsrde`）
2. P02：`定价单列表`（`KZaTItywCKU`）
3. P03：`新增定价单`（`IGWcQ9MIPF2`）
4. P04：`新建页面的批量导入功能 (定价单)`（`3TF_zII-e9XW`）
5. P05：`新建审批功能`（`K5R_ncziOyhh`）
6. P06：`列表导入定价单`（`alFPnldjtDsI`）
7. P07：`启用禁用定价单`（`KlSu2mbY-gMm`）
8. P08：`驳回后-修改定价单`（`DuSdehkq86yQ`）
9. P09：`生成报价单`（`fcMhpszIPaU3`）
10. P10：`审批进度-通用-定价单`（`g9-0IH-By5SS`）
11. P11：`查看定价单`（`qKQFoTiJ_pJF`）
12. P12：`定价单详情-价格清单`（`QnVifFk_DgjA`）
13. P13：`定价单详情-基本信息`（`QM3riPgof5FD`）
14. P14：`定价单详情-关联客户`（`Ma40zSrpWTmC`）
15. P15：`定价单详情-修改记录`（`vejBh8BvVoUa`）
16. P16：`定价单详情-关联报价单`（`c-5A_VCxnl5H`）
17. P17：`定价单详情-动态`（`SrBeGEAAqV5-`）
18. P18：`详情-文件（通用）`（`qELtLSudO3XI`）
19. P19：`详情-签审记录（通用）`（`kKVznlUS1AT9`）

## 3. 无法直读外链、未部署模板与环境说明

| 类别 | 对象 / 来源 | 原因与当前边界 |
| --- | --- | --- |
| 企业腾讯文档外链（P02） | [定价单、报价单生成编号中地区简称字母规则](https://saas.docs.qq.com/sheet/DTEhKZ0FKZGNXb0RpRVNITXVz?tab=rbcujx) | **已读取归档（2026-12-01）**：用户提供截图，已脱敏转写至 [external-docs-20261201.md](external-docs-20261201.md) |
| 企业腾讯文档外链（P02） | [定价明细导出样例](https://saas.docs.qq.com/sheet/DTGRBdVJnTUVBYkN5TW9iR3NI?tab=000001) | **已读取归档（2026-12-01）**：用户提供 `.xlsx` 样表，已提取 31 列结构至 [external-docs-20261201.md](external-docs-20261201.md) |
| 运行时 Excel 导入模板（P04、P06） | 关联方/非关联方物料明细导入模板、关联方/非关联方批量导入模板 | 由运行时系统下载，静态资源未附带 `.xlsx` 原件；格销通 QA 定价单页面当前仍 404 |
| 演示页面（内嵌需求说明已采信；UI 仅背景参考） | `https://sales-platform-demo.pages.dev/hub#proto` | 2026-12-01 已提取其内嵌红点需求说明、本页需求与总需求归档至 [demo-site-specs-20261201.md](demo-site-specs-20261201.md)；演示站前端 UI 实现仍严禁用于 QA 页面采样或用例操作依据 |
| 知识库 MCP（`asynctest-kb`） | 「格销通」（ID `37`）、「统一用户管理平台-新」（ID `38`） | 2026-12-01 已实查确认：两项目均 `item_count = 0`、`initialized = false`，暂无现行知识条目；`asynctest-mind`/`nexofolio` 亦已就绪，仅 `chrome-devtools-headless` 暂未加载 |
| QA 环境登记（本阶段不登录操作） | 格销通 QA：`http://gso-frontend.gso-qa/login`；私有统一用户管理平台 QA：`http://gso-rms-frontend.gso-qa/login` | 用户名 `sheldon`（口令仅存本机安全存储，不写入仓库）；当前阶段不访问 |

## 4. 脱敏核查结论

- 已对所有摘录文本执行检查：不包含密码、Token、Cookie、完整认证会话、真实手机号/邮箱或真实生产客户私密数据；原型界面示例姓名、工号与虚拟客户代码均明确标注为原型示意数据。
- 原始抓取 HTML / JSON / 图片保留在被 `.gitignore` 忽略的 `.local/73111/` 目录，不提交入库。
