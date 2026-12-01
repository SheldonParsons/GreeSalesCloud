# 商用订单的业务链路与上线风险

取证基线为 2026-12-01，格销通已纳入当日归档的内嵌需求说明及用户定稿（`8ddc23a`）。这个工作台收录了两端的需求、脱敏 QA/UAT 台账、UI 能力代码和配置。下文用**已确认**标识用户澄清或已回读的知识，用**QA 留样**标识特定样本和接口行为，用**方案**标识 PRD 或原型，用**风险假设**标识需要用对照样本证实的故障模式。业务服务源码、可验证的完整 DDL、支付与退款写接口契约均未随仓库交付。优先级是本次回归排序，所有新增场景均待执行。[系统范围](../context/systems.md) · [需求索引](../requirements/README.md) · [回归矩阵](02_regression_and_edge_case_matrix.md)

## 从哪个节点开始查

| 首查节点 | 触发条件与可能影响 | 用哪两份独立证据判定 | 矩阵入口 |
| --- | --- | --- | --- |
| 支付、退款结果未知 | 收到资金回执时订单端超时，再次提交可能重复扣款或退款。金额字符串、空值和显示舍入也可能掩盖差额 | 同一订单号的支付或退款业务流水合计，对比有价格权限的订单记录。先确认币种、快照时点、分期及退款口径 | [FIN-01～FIN-09](02_regression_and_edge_case_matrix.md#order-money) |
| 销售审核的库存分流 | ERP 库存迟到，或两人同时对一条需求明细确认“库存充足”和“提交排产”，可能漏产或重复排产 | 同商品编码的库存／生产计划明细，对比同一需求行的最终分单状态、基地说明和 HCH 接收结果 | [INV-01～INV-08](02_regression_and_edge_case_matrix.md#stock) |
| 审批任务交接、会签和回推 | 两个候选人领取一张单、旧页再签、非标会签少一方或 HCH 回执丢失，可导致重复生效、提前改交期 | 原流程实例及本轮任务记录，对比业务对象当前节点、获批值、下游同号结果 | [APR-01～APR-05](02_regression_and_edge_case_matrix.md#approval)、[REV-01～REV-07](02_regression_and_edge_case_matrix.md#order-review) |
| 非标点配置生效 | 未配置被解释为零价，或中间节点同意就通知订单，可引起错价下单 | 正式非标点详情和审批单各取一份，再查订单接收的同版配置和下单结果 | [MAT-01～MAT-06](02_regression_and_edge_case_matrix.md#materials) |
| 核价清单导入 | 前导零丢失、同码用了全量而非差额、缺码只导入完整行，都会改变核价基础 | 源方案逐行对预览，再对提交后重开的子单甲、同主单子单乙及下游核对页 | [AI-01～AI-08](02_regression_and_edge_case_matrix.md#pricing-ai) |
| 权限范围与身份 | 错绑账号、监管集合少一层交集、导出沿用前一人的结果，会暴露跨公司订单或价格 | 权限内外两组已知存在的样本。对照相同筛选的列表、明细、导出和拥有方回查 | [身份](02_regression_and_edge_case_matrix.md#identity)、[报表](02_regression_and_edge_case_matrix.md#reports)、[知识](02_regression_and_edge_case_matrix.md#knowledge)、[定价](02_regression_and_edge_case_matrix.md#gso) |
| 超期清单和统计时点 | 普通列表可用但超期接口 404，页面可能把故障画成零。沿用旧岗位或旧轮耗时会误催办 | 同一统计时刻的 count 与完整分页，对照同号实际待办、签字和轮次起点 | [SLA-01～SLA-05](02_regression_and_edge_case_matrix.md#approval) |
| 格销通定价限额 | 不同客户同时提交报价，若各自读取同一余额，合计可能超可用量 | 同一定价单物料行的所有关联报价，对照已使用数量、可使用数量以及批复价 | [GSO 组](02_regression_and_edge_case_matrix.md#gso)，独立系统的方案验证 |

11 月 30 日，348610 的同一待接子单在两名应接人的完整清单中均出现一次。348576 的历史核对单仍返回旧的“商技部技术人员答复”。同一轮次要同时核“有没有这张单”和“谁正在办哪一步”。[超期复测总账](../requirements/72838/runs/20261126-qa/case-ledger.md)

核价工单 348529 定向复测确认三条带完整编码的行已回填，随后取消审批。需要验证持久化时，应取已提交的另一专用子单重开，并保留同主单兄弟项作对照。知识工单候选 005 的原失败请求和后续两组成功创建也按各自型号、关键词和回执分开核对。[核价复测](../requirements/72843/runs/20261130-bug-retest/README.md) · [知识新增复测](../requirements/72844/runs/20261127-bug005-retest.md)

## 业务对象如何交接

| 业务链路及依据 | 上游 → 触发动作 → 下游 | 关联键与失败边界 |
| --- | --- | --- |
| 登录与授权，71417 已确认 | CRM、商用管理端或客户端勾选协议 → 格力互联返回内邮 → 来源应用领取 → IAM 按账号匹配并查资格 → 进入来源应用默认业务页 | 用“来源应用＋返回内邮对应的账号”复核主体。无匹配不建号，禁用、离职、无角色或渠道公司停用均需按其资格检查。三端各自登录。[SSO 需求](../requirements/71417/README.md) |
| 咨询建单与答复，71652、1130 已确认 | 客户端手工／Excel 卡片 → 主单和逐卡子单 → 销司内审（依流程配置）→ 商经接单、技术答复、核对 → 完结或驳回重提 | 一主多子，每个子单独立办理。主单附件、卡片附件、子单要求历史各有归属。自定义申请型号应逐字带到该子单的下游节点。[71652](../requirements/71652/README.md) · [1130 变更](../requirements/1130-申请型号自定义确认/README.md) |
| 审批与超期，72838 已确认／QA 留样 | CRM 审批配置给出候选人 → 当前人实际领取、退回或签字 → 个人待办及超期清单变化 → 按子单统计 | 锁定子单号、流程实例、任务、办理人、本轮起点及统计时刻。销售公司分支已有执行记录。多人共同待接时各见一次，一人接走后原候选均退出该轮。[现行计时表](../requirements/72838/README.md) · [逐场景台账](../requirements/72838/runs/20261126-qa/case-ledger.md) |
| 核价 AI，72843 已确认／QA 留样 | 有核价编辑权的非标产品选型答复人提交文本、DOCX 或 XLSX → AI 识别 → 商品中心匹配 → 核对／确认回填 → 提交审批 → 重开／下游核对 | 依核价对象和参考成品码检查分组，生产用编码逐字匹配，方向与正数量分开。存在缺量、缺码或方向不明时整批拦截。覆盖或追加均被接受，表单回填与持久保存各自取证。[核价规则](../requirements/72843/README.md) · [定向复测边界](../requirements/72843/runs/20261130-bug-retest/README.md) |
| 非标点到订单，69610 已确认 | 管理端商品／生产用编码／非标点／增减物料 → 新增或调整审批 → 全部通过才刷新正式配置 → 合条件的变更同步订单端 | 手工新增的重复检查按生产用编码＋非标点。导入与库内已有组合比较按商品编码＋非标点。未配置无对应价格且不能发起订单。未配置改已配置获批需同步商品型号、商品编码、生产用编码、非标点 ID、货期、配置状态及增减物料。历史订单是否重算、接收范围及传输格式待确认。[导入规则](../requirements/69610/knowledge-drafts/04-publication-preview.md) · [订单联动](../requirements/69610/knowledge-drafts/08-publication-preview.md) |
| 订单与排产，69974 方案 | 订单审批通过 → 订单行推送、需求计划明细待销售审核 → 库存充足在该层结束，需排产拆基地说明 → HCH 指派 → 生产计划 → ERP 生产订单、BI 完工回流 → 订单评审闭环并回推 HCH | 明细可拆多条基地说明，每一说明最多对应一条后来创建的生产计划。付款／退款与排产之间的强制调用次序未取证。排产单元、订单号和商品编码承担不同的对账粒度。[销售审核分析](../requirements/69974/analysis.md) · [履约 PRD §6–8](../requirements/69974/sources/履约监控二期方案-整体方案PRD.md) |
| 咨询报表与知识，69772、72844 | 子单、审批、项目负责／协作关系 → 查询集合 → 看板／明细／导出。另一路由管理端维护知识 → 检索同步 → 新对话引用 | 报表按子单去重。知识按知识编号核对，来源子单号可留空，有值时须存在。问答另核索引同步、来源和对照答案。[统计口径](../requirements/69772/confirmation-list.md) · [知识管理](../requirements/72844/README.md) |
| 独立业务，73111 方案、68701 专项 | 格销通私有 IAM → 定价审批 → 生效且启用的定价单 → 报价引用、占用、释放。金叶轮仅平台菜单和数据字典 | 定价按账套／定价单／物料行核算跨客户共享额度。金叶轮按角色菜单关系、字典类型和稳定项值核对引用。两者未提供与商用销售审核的直连契约。[格销通](../requirements/73111/analysis.md) · [金叶轮](../requirements/68701/README.md) |

## 状态机与持久化核对

| 对象 | 有业务含义的迁移／条件 | 一次提交后必须能查回什么 |
| --- | --- | --- |
| 咨询子单及历史 | 提交后进入实际配置的审批路线。销售公司正常接单进入技术答复，内部退回交实际接收岗，驳回销司交创建人。重提即新增历史，即使正文相同。已完结不能再走该路径 | 同一子单号的旧版和当前版依提交时间升序。未完结旧单在部署后首次重提保留部署前最后一次提交。其他子单的状态和历史仍对应各自原值。[历史专项](../requirements/71652/consultation-history/README.md) |
| 超期计时轮次 | 商经业务待接 **3:37:30**、商经技术答复 **36:15:00**、商技答复 **21:45:00**。上海普通工作日全天累计，跳过周六、周日和法定节假日。已知岗位收到内部驳回时重算本轮 | 对照同一统计时刻与实际任务起点，超期部分为 max(0, 有效秒数 − 岗位时限)。按分钟验显示，阈值两侧取点。核对岗时限、节假日专项实测及同岗转办分别保留边界。[时间规则及修正](../requirements/72838/README.md) |
| 机型非标点 | 配置状态为未配置／已配置。新增审批中 → 全过为待启用，新增被驳回可编辑走原流程。调整状态为“－／审批中／已通过／已驳回”，调整驳回再发起会新增审批单 | 正式值和申请值分别读。未配置→已配置终审后为已启用。原已配置且已禁用、仅调整数量获批仍已禁用。已配置的增减物料可同时为空。[调整规则](../requirements/69610/knowledge-drafts/05-publication-preview.md) |
| 需求计划明细及基地说明 | 待处理 → 已分单（无需排产，仅查看）或已分单（需排产）。基地说明待指派（无计划）→ 待排产（已有计划，排产时间空或在未来）→ 已排产 → 已完成 | 一个明细下逐条查基地说明及交货日期。日期已到且完工量小于排产量时为已排产，等量时完成。零排产量和超额回流先核有效性。[销售审核规格](../requirements/69974/sources/履约监控二期方案-页面规格说明-销售审核.md) |
| 生产计划及订单评审 | 待下发 → 已排产（有 ERP 行且排产量大于零）→ 生产中（0 < 完工量 < 排产量）→ 已完工。已取消为预留。无计划或已完工仅查看。可评审状态下，同基地说明同一时刻仅一张进行中评审 | 销售发起重大变更／客户加急。标准商品直接生产部审批，非标须技术、采购会签再到生产部。记录发起快照、实际签审、监控器状态、字段日志及 HCH 回执。流程 key 为 `ps_order_demand_plan_review__change`。暂停生产选项由现场执行。[履约 PRD](../requirements/69974/sources/履约监控二期方案-整体方案PRD.md) |
| 格销通定价及报价 | 草稿无正式单号 → 审批中 → 生效中／已驳回。退回前序节点仍在审批中，退回发起人／结束才为已驳回，驳回重提沿用单号。所有行到期后已失效，启用／禁用独立。无审批流或总公司用户提交均拦截 | 报价提交审批占量，仅驳回／删除释放。报价禁用或超有效期均保留占用。有限额时逐行核“可使用＝总量−已使用”，关联方留空为不限。关联方按不含税价、非关联方按含税价核批复与报价下限。如开放审批中撤回，额度表现留作用例评审附注。[定价原型整理](../requirements/73111/analysis.md) · [开放问题](../requirements/73111/confirmation-list.md) |

### 物理表和逻辑对象

| 证据层次 | 可定位的字段或对象 | 现场核对方式 |
| --- | --- | --- |
| PRD 具名表 | `ps_order_demand_plan_detail_production_scheduling.delivery_time` 为基地说明交货日期。订单明细的 `delivery_date` 为计划发货日期。PRD 记载基地说明的排产状态当时尚需落地 | 令一个明细的两条基地说明具有不同日期，同时保留订单计划发货日，比对三处。具体主外键和新状态字段依目标构建确认 |
| PRD 具名表 | `ps_monthly_production_plan_detail` 有 `production_scheduling_time`、`production_scheduling_num`、`completed_quantity`。ERP 生产订单完工数据经 BI 回流 | 固定计划主键和 BI 批次取数。先按一条计划判断状态，再按商品编码汇总排产量减完工量。明细关联展开后重复求和会放大已排未完 |
| 接口对象 | 订单 `id/code/orderStatus/totalAmount/actualPaymentAmount/refundStatus/refundTimes`。咨询主单 `consultTechnology`、子项 `technologyItem`。非标点 `configId/configStatus/status/adjustId` 和两组物料 | 用已知业务号交叉核对记录 ID。金额可能是十进制字符串，也有字段为 null。三类状态分别绑定页面已确认的样本值。物理表名及数字枚举未取得 |
| 逻辑台账 | 付款／退款、审批轮次、库存分流、非标点订单通知、知识与 AI 检索、报价占量 | 用业务号＋明细／轮次＋前后时间窗，比对两端快照或只读流水。独立详情回读能证明业务可见状态。原始数据库行、审计或下游收据不可见时，分别标记缺证 |

以下为只读 SQL 模板。先用该环境数据字典将尖括号替换为实际主键列，再绑定本次单据关联出的 ID。第二条只查该基地说明已关联的计划。有多条说明时逐条取数，以保留基数和零关联情形。[表和字段出处](../requirements/69974/sources/履约监控二期方案-整体方案PRD.md)

```sql
SELECT delivery_time
FROM ps_order_demand_plan_detail_production_scheduling
WHERE <基地说明主键列> = :base_id;

SELECT production_scheduling_time, production_scheduling_num, completed_quantity
FROM ps_monthly_production_plan_detail
WHERE <生产计划主键列> = :plan_id;
```

## 接口依赖速查

以下路径按“网关前缀＋相对路径”拼接。来源为 NexoFolio「商用订单管理系统／测试环境」相应目录的历史描述、订单及详情留样，以及 72838、72844 运行台账。表内写接口用于辨认页面回执。冒烟脚本只调用标注的查询。认证请求头的有效值来自当次会话。各域出现过 `HTTP 200 / code="00000"`，业务结论还要核对对象、明细及独立回读。[环境与鉴权依据](../context/tools.md) · [脚本及取样入口](03_test_scripts/README.md)

| 网关前缀 | 路径与方法 | 上游给什么、下游看什么 |
| --- | --- | --- |
| `/gateway/gree-business-order-consult/consult-api/v1` | `POST /manager/consultTechnology/page` → `GET /manager/consultTechnology/detail/{id}`（冒烟） | 分页留样有 `page/size/itemCodeAllLike/orgType/isMyApproval`。选已核实的一行，详情对 `consultTechnology.id/code/status`、`technologyItem.code/consultTechnologyId`。一般列表、我的待办及超期清单各有筛选语义 |
| 同上 | `GET /manager/consultTechnology/overdue/count`、`POST /manager/consultTechnology/overdue/list` | 个人清单分页的 `data.records[].itemCode/processInstanceId/currentNodeName/approverList/overdueSeconds/overdueDurationStr` 对实际子单和办理轮次。count 和 list 任一侧不可用时停止判零。[11/30 同号对账](../requirements/72838/runs/20261126-qa/case-ledger.md) |
| 同上 | `POST /client/consultTechnologyReplyPricing/listById` | 留样输入 `consultTechnologyId`，返回行有 `consultTechnologyItemId/code/modelOrName/type/qty/unit`。按父子键、页面清单验证对应关系。`type` 枚举与 `code` 的字段语义待本环境映射。此查询与管理端 AI 识别分属不同步骤 |
| `/gateway/gree-cos-commodity/admin-api/v1` | `POST /commodityModelNonstandardPoint/page`、`GET /commodityModelNonstandardPoint/view/{id}`（冒烟）、`POST /commodityModelNonstandardPoint/adjust` | 详情按 `id/commodityCode/productionCode/configStatus/status` 和 `addMaterials/reduceMaterials[].materialCode/quantity` 对照。调整样本有 HTTP 200 且 `data.success=false`、`data.failList[].failReason`，以及 `B0001`。历史空物料失败与现行可空规则分别核验 |
| `/gateway/gree-crm-activiti/activiti-api/v1` | `POST /actFormFieldPermission/queryTaskFormFieldPermission`、`POST /activitiFlow/completeTask`、`GET /activitiFlow/listTasksByInstance`、`GET /activitiFlow/listUserTodoTasks` | 辨认 `taskId/processInstanceId/taskKey`。处理一次后对同实例的签审记录、当前待办及业务状态。历史任务接口返回范围未确认，仍需查当事人待办。相同字段名不足以证明每条业务路线均调用这些接口 |
| `/gateway/gree-business-order-order/order-api/v1` | `POST /client/orderInfo/page`、`POST /manager/orderInfo/page`（后者冒烟） | 留样 `orderType/page/size`，返回 `data.current/total/records`。记录含 `code/orderStatus/approvalPassTime/totalAmount/actualPaymentAmount/payableAmount/nowPayableAmount/refundStatus/refundTimes`。某些为空。以同单授权基线和资金流水校金额，状态数值、单位、折扣公式及分页上限需另核 |
| 路由片段／异步依赖 | `consultKnowledgeBase/add` 为新增知识的已观察片段。问答侧出现过 `queryOrderConsultReply` 的页面过程说明。ERP、BI、HCH、订单通知和格销通报价未取得可直接调用的完整写契约 | 知识保存按编号、型号、关键词与候选答案回查。HCH 以基地说明＋评审单，BI 以生产计划＋回流批次，报价以定价单＋物料行＋报价单查结果。HTTP、索引完成或文字推理过程各自证明的范围不同。[知识 QA 台账](../requirements/72844/runs/20261126-ui-execution.md) |

可复用的客户端读路径为 `salescloud.client.consultation.query-and-read-child@0.1.0`，其依赖为 `read-child-detail@0.1.1`。代码在指定 QA 客户端按账号、主子单号、项目、型号、状态和要求文字对照详情。接单脚本只回报接单反馈，下一步须从可见该单的角色查状态。UI 复测按既有执行分工走原入口。[客户端查询实现](../ui-automation/platforms/salescloud/client/consultation/query-and-read-child/run.mjs) · [能力目录](../ui-automation/catalog.json) · [只读运行库](../ui-automation/runtime/README.md)

## 验收仍依赖的证据

| 事项 | 继续判定需要什么 | 缺少时可以确认的部分 |
| --- | --- | --- |
| 资金、折扣、真实库存预占 | 支付／退款成功的流水定义、币种与舍入层级、折扣叠加顺序。如有库存预占，明确仓库和释放事件 | 可以核同号金额是否跨对象污染、是否把空值变零、已排未完是否重复累计、同一需求是否走了两条分流 |
| 异步和部分失败 | 接收方可查回执、允许同步时限、重复事件与新旧版本规则 | 能确认上游已提交、拒绝或结果未知。未取得接收结果的记录保留待核，避免用重复发单“补验证” |
| 69974、73111 尚待定的口径 | 69974 已处理“提交”、多基地日期回写范围及列表状态来源。73111 的单价 2／6 位精度、详情合计取单价或数量乘价及批量导入非 RMB 的处理。格销通无价格权限导出须整列删除四个价格字段，已可直接验 | 可以先验越界暴露、重复扣占和同一对象前后矛盾。具体分支的金额预期按已签规则填写。[69974 待确认项](../requirements/69974/analysis.md) · [73111 集中清单](../requirements/73111/confirmation-list.md) |
