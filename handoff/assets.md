# 交接资产清单

2026-11-30 在原 Mac 上核对。下表中的工作台内链接随 Git 检出可用，绝对路径指原机。接手机器若使用其他目录，先按“批次／需求／文件名”映射，再对照保存版本。账号、会话和远端系统权限通过各自的授权渠道取得。

## 工作目录

| 资产 | 原机入口及用途 | 移交时要核实 |
| --- | --- | --- |
| 测试工作台 | `/Users/sheldon/Documents/GithubProject/GreeSalesCloud`，远端为 [SheldonParsons/GreeSalesCloud](https://github.com/SheldonParsons/GreeSalesCloud)。仓库内有[需求索引](../requirements/README.md)、业务规则、台账、脱敏回执和共用测试能力 | 核对 `main` 的提交号、工作区差异，以及下文列出的本机资料。 |
| 需求原文、原型和规则来源 | 从需求 README 找当期原型、`sources/`、`analysis.md` 及用户最后确认的日期。例如 [69974 原始材料索引](../requirements/69974/sources/README.md)、[72838 范围和计时规则](../requirements/72838/README.md)。 | 外部原型沿用原平台的访问权限。历史版本和 QA 观察各自保留出处。新口径改变预期时先定位受影响的场景，再采用相应复测结论。 |
| 正式 Mind 与测试输入 | [CRM 2026 目录](/Users/sheldon/Documents/crm/2026)，按批次存放 | 按下表确定唯一正式文件。在 Mind MCP 中读实际 `filePath`、窗口标识及保存状态，写后从同一路径回读。未保存修改由原维护者交棒。 |
| BUG 正文与证据 | [Sheldon-Docs/bug](/Users/sheldon/Documents/GithubProject/Sheldon-Docs/bug)，1130 按需求再分目录 | 正文可能含仅供本机使用的测试账号信息。按授权挑选脱敏材料移交，保留每稿相对图片路径和其 `assets/`。整库 Git 历史、凭据和原始会话不进入普通交接包。 |
| 环境与认证依赖 | [GreeProject](/Users/sheldon/Documents/GithubProject/GreeProject/README.md) 提供 QA/UAT 的订单管理端、客户端、CRM、IAM 配置。金叶轮入口另见[环境说明](../context/environments.md)。 | 分环境读原机 [qa.yaml](/Users/sheldon/Documents/GithubProject/GreeProject/automation/environments/qa.yaml) 或 [uat.yaml](/Users/sheldon/Documents/GithubProject/GreeProject/automation/environments/uat.yaml) 的 `login_url`。目标应用、账号和角色各自核实，脚本自助和支持升级按[现行工具规则](../context/tools.md)。 |
| 流程 Skill 与治理 | 本工作台维护[测试方法与治理](../governance/README.md)，Skill 的维护工程及其[独立交接](/Users/sheldon/Documents/GithubProject/VeriForge/HANDOFF.md)在 `VeriForge` | 需要改 Skill 时从[迁移说明](../skill-development/README.md)进入 VeriForge/main。当前业务用例在本工作台与 CRM 批次目录维护。 |
| 工单、知识库与任务表 | 禅道的状态及正式附件按工单号定位。AsyncTest 知识库按项目及条目引用定位，测试任务分配表由原业务系统维护。 | 仅在当次授权范围操作。分配表写入前回读子表、表头及“负责人＝李博”的目标行。禅道先查已有单与最新回执。[工具规则](../context/tools.md) · [提单回读](../ui-automation/platforms/zentao/shared/bugs/submission-handoff.md) |

## 已定位的正式用例

下列 9 份文件均在原机磁盘找到。短摘要取自本次读取的文件，用于识别交接时的版本。换机复制时应在两端比较同一文件的完整 SHA-256。后续有新保存记录时以已核实的正式文件为准。69974 当前只到分析阶段。

| 批次 | 需求 | 正式工作文件 | SHA-256 前 12 位 |
| --- | --- | --- | --- |
| 0930 | 69772 | [V7.31版本_商用订单系统_技术咨询单报表可视化图表展示_lb_20260930.amind](/Users/sheldon/Documents/crm/2026/0930/V7.31版本_商用订单系统_技术咨询单报表可视化图表展示_lb_20260930.amind) | `093e80702587` |
| 0930 | 69610 | [V7.31版本_机型非标点增加未维护增减物料配置状态字段处理逻辑_lb_20260930.amind](/Users/sheldon/Documents/crm/2026/0930/V7.31版本_机型非标点增加未维护增减物料配置状态字段处理逻辑_lb_20260930.amind) | `11b953355ccf` |
| 1030 | 71417 | [V7.32版本_ 单点登录_lb_20261030.amind](</Users/sheldon/Documents/crm/2026/1030/V7.32版本_ 单点登录_lb_20261030.amind>) | `0d8f1735760e` |
| 1030 | 68701 | [V7.32版本_金叶轮菜单管理与数据字典_lb_20261030.amind](/Users/sheldon/Documents/crm/2026/1030/V7.32版本_金叶轮菜单管理与数据字典_lb_20261030.amind) | `415b7277caa0` |
| 1030 | 71652 | [V7.32版本_项目技术咨询单交互优化与历史版本查看_lb_20261030.amind](/Users/sheldon/Documents/crm/2026/1030/V7.32版本_项目技术咨询单交互优化与历史版本查看_lb_20261030.amind) | `c99a3a0b3b7d` |
| 1130 | 72844 | [V7.33版本_咨询单AI知识库管理_lb_20261130.amind](/Users/sheldon/Documents/crm/2026/1130/V7.33版本_咨询单AI知识库管理_lb_20261130.amind) | `fe9653e3ba93` |
| 1130 | 72843 | [V7.33版本_非标产品选型咨询单核价信息AI导入解析_lb_20261130.amind](/Users/sheldon/Documents/crm/2026/1130/V7.33版本_非标产品选型咨询单核价信息AI导入解析_lb_20261130.amind) | `d30d7e6e9c1d` |
| 1130 | 72838 | [V7.33版本_项目技术咨询单增加超期咨询单_lb_20261130.amind](/Users/sheldon/Documents/crm/2026/1130/V7.33版本_项目技术咨询单增加超期咨询单_lb_20261130.amind) | `cee568a3dc8e` |
| 1130 | 1130 临时 | [V7.33版本_项目技术咨询审批申请型号自定义确认_lb_20261130.amind](/Users/sheldon/Documents/crm/2026/1130/V7.33版本_项目技术咨询审批申请型号自定义确认_lb_20261130.amind) | `52db3b733cff` |

72838 的仓库同名件保留了早期 42 场景快照，正式 41 条在 1130。71417 的正式文件名在下划线后有一个空格。需求目录的 [11/23 沉淀图](../requirements/71417/71417_需求与会话补充沉淀_20261123.amind)另作资料留存。69610 的导图已归档，用户取消了覆盖核对。

1130 下还保有 72843 的六份 Excel 输入，文件名、用途和实际上传依据见[需求的 Excel 测试文件表](../requirements/72843/README.md)。移交真实输入文件时保留其字节和名称，排除 Office 临时锁文件。临时需求另有[内嵌截图的 QA 分发稿](/Users/sheldon/Documents/crm/2026/1130/申请型号自定义确认_QA测试记录_分发版_20261124.md)，UAT 结果见[两环境回执](../requirements/1130-申请型号自定义确认/README.md)。

## BUG 与本机证据

| 原机目录 | 盘点结果与接手依据 |
| --- | --- |
| [1130/72838](/Users/sheldon/Documents/GithubProject/Sheldon-Docs/bug/1130/72838) | 6 份本地稿，03、05 已撤回。按[总账](../requirements/72838/runs/20261126-qa/case-ledger.md)查现行判定、工单号和后续复测。 |
| [1130/72843](/Users/sheldon/Documents/GithubProject/Sheldon-Docs/bug/1130/72843) | 7 份。双参考码间歇错误原稿注明失败截图待补，其余已有内嵌图可定位。三张已关闭工单另有[关闭回执](../requirements/72843/runs/20261130-bug-retest/README.md)。 |
| [1130/72844](/Users/sheldon/Documents/GithubProject/Sheldon-Docs/bug/1130/72844) | 6 份。001、002、003、006 已有禅道回执，004 为探索发现，005 的本轮复测未复现。各稿的截图、标注规格与提单回执在本需求的 `assets/`。 |
| [68701](/Users/sheldon/Documents/GithubProject/Sheldon-Docs/bug/68701)、[71417](/Users/sheldon/Documents/GithubProject/Sheldon-Docs/bug/71417)、[71652](/Users/sheldon/Documents/GithubProject/Sheldon-Docs/bug/71652) | 旧批次沿用各自原目录。各项提交、关闭、撤回以需求 README 中的工单号和对应回执为准。 |

工作台的 `.local/` 不随 Git 交付。1130 本机取证入口包括 `.local/72838-qa-20261126/`、`.local/72843/`、`.local/72844/` 和 `.local/1130-申请型号自定义确认/20261124-qa/`。先读需求的 `runs/` 找到确切场景或业务键，只移交本次需要且可共享的证据。11/30 按已登记的日历／恢复脚本名只读查看进程时未见匹配项，007 的工单复测则由原 Terra 单独承接。旧定时计划是否跑成，须以对应实时时刻的操作和业务回执判定。

## 知识与工具入口

- 11/30 以只读项目概览核对了商用订单客户端 **2**、管理端 **6**、客户资源管理系统 **3**、统一用户管理平台 **7**、金叶轮 **36**。读取与写入前都核对返回的项目身份。71417 的跨端主条目在 CRM 项目 3。71652 的本期沉淀在项目 2 和 6。[71417 回执](../requirements/71417/knowledge-sync.md) · [71652 回执](../requirements/71652/knowledge-sync.md)
- Mind 用 `asynctest-mind`，业务知识用 `asynctest-kb`。本次只读列出了正式 72838 的 Mind 窗口并读到需求节点和业务组，未打开其他导图。接手后按实际文件重新取窗口标识。本次治理宿主可调用 Mind 和 KB，Chrome DevTools MCP 未列在其工具清单中。原执行会话和接手宿主各自核对实际连接。
- 页面执行从 [UI 能力目录](../ui-automation/README.md)和[只读运行入口](../ui-automation/runtime/README.md)核能力、环境及角色。静默批次只在已核实的独立 headless 实例操作。账号、角色和菜单缺口找 [IAM 专责](codex://threads/01a215b2-0360-7f12-974d-8159f92d84c8)。账号 Token 在原授权范围内自助取得，报错、结果不明或不支持时找 [Token 支持](codex://threads/01a21aca-3f50-7581-9355-b963fb76bb87)。需要人工验证时保留该步骤。跨机器传递的是可授权访问的资源位置，密码、Token、Cookie 和浏览器会话留在原有安全渠道。
- 接口资料可在有权限的 NexoFolio 项目和对应环境查阅。历史收录的请求用于定位，业务成功以本轮真实响应及业务状态回读为据。

## 换机或换执行者

1. 检出测试工作台，记录提交号并对照[需求索引](../requirements/README.md)。把表中已获准移交的本机目录映射为接手机上的实际路径。Codex 会话链接只作追溯，无法访问时先用书面接手摘要和台账。
2. 在接收端打开本次要用的正式导图，按完整 SHA-256 对照源文件，抽查 BUG 正文中的相对图片，复用 Excel 时核输入版本。缺原件、附件或工具时标注所影响的具体场景。
3. 盘点前原工作区已有其他会话的未提交修改。按下表确定需要哪一份，先用 `git status --short` 核对现状和归属，再由维护者单独移交。
4. 对仍在进行的事项，交接到具体执行者、专用业务编号、最近一次写动作、回读和未完成的断言。在原会话交棒之前，可先只读核对。生产点检、角色调整、禅道和知识写入分别沿用各自明确的授权。

| 原机工作区增量 | 接手时如何处置 |
| --- | --- |
| 68701、71652、72844 的仓库同名 Mind | 保留原修改。正式工作件按上方 1030／1130 的绝对路径定位。 |
| 71417 的 `runs/20261029-bug344595-retest/` | 复测 README 有本地差异，`closure.json` 为本机额外回执。若需核关闭附件，让原维护者按授权移交该回执。 |
| 71652 的 `runs/20261027-ui-full/workers/` | technical 分片 README 有本地差异。nonstandard 的参数表 PDF、`candidate-check.md`、`current-long-evidence/` 为本地材料，仅按具体复测所需选取。 |
| 72843 的 11/26 执行 README、临时需求的 `README_副本.md` | 前者工作区含 BUG 路径订正，现行目录见上方 BUG 表。临时需求以[独立入口](../requirements/1130-申请型号自定义确认/README.md)定位正式源。 |
