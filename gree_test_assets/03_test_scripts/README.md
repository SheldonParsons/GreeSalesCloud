# GreeSalesCloud 测试辅助脚本

在仓库根目录进入本目录。需要 Python 3.9 或以上及系统 IANA 时区数据，四个辅助脚本与自检均只用标准库。日常可用它们检查接口是否读到了**预先指定的那一张业务单**，生成有答案的核价输入，或独立复算超期和库存数量。

```sh
cd gree_test_assets/03_test_scripts
set -o pipefail
python3 test_assets.py
python3 make_fixtures.py --emit replay | python3 smoke.py --config qa.example.json --replay -
python3 make_fixtures.py --emit stock | python3 reconcile_stock.py -
```

自检覆盖 HTTP 404 与 200 串子单、重复物料、金额空值、跨周末及不完整库存快照。第一条管道应输出三行 `REPLAY … PASS`。第二条应输出 `PASS 计划数=2 计算已排未完=5 展示值=5`。示例 JSON 里的业务号、ID、原始状态值和回包均为合成数据。这些命令离线运行。[环境配置样例](qa.example.json) · [对应回归矩阵](../02_regression_and_edge_case_matrix.md)

## 1. 接口冒烟

下列三个查询来自 NexoFolio「商用订单管理系统／测试环境」。已核对留样的请求 URL 与响应结构。表内短编号是留样检索键。当前 QA 构建、账号权限和枚举值从本轮的业务基线取得。[冒烟脚本](smoke.py) · [接口前缀与业务依赖](../01_core_business_and_risk_map.md)

| 选择 | 方法和路径 | 独立基线及断言 | 历史留样 |
| --- | --- | --- | --- |
| `--case consult` | GET `/gateway/gree-business-order-consult/consult-api/v1/manager/consultTechnology/detail/{id}` | 选能从该详情返回指定子项的样本。核主单 id、code、status，子项 code 及 consultTechnologyId 与主 ID 的关联。适合 CON-04 的单次读取 | 咨询业务 · `2428f5ab389c1c85` |
| `--case material` | GET `/gateway/gree-cos-commodity/admin-api/v1/commodityModelNonstandardPoint/view/{id}` | 核记录 ID、商品码、生产用编码、配置和业务状态，以及增减两个方向的全部物料编码、数量与出现次数。保留前导零，忽略行序 | 商品中心 · `223f4c753768b84c` |
| `--case order` | POST `/gateway/gree-business-order-order/order-api/v1/manager/orderInfo/page` | 请求仅含 orderType、page、size。在指定页按订单号及 ID 核对同一条、原始状态、totalAmount 和 actualPaymentAmount。十进制数精确比较，显式 null 与零分别判定 | 订单与交付 · `025273c26e2eb4c3` |

### 离线回放与故障对照

`--replay` 接受一个 JSON 文件或标准输入。键名为 `consult`、`material`、`order`，每项有整数 `http_status` 和已脱敏的 JSON `body`。仅查一项时可以只给该项。样例保留了校验所需的接口原始字段，可直接用生成器查看。基线应取自独立的已审批单、商品配置或业务台账。用同一实际回包同时生成输入与预期会掩盖串单。

以下命令保留 HTTP 200 和业务码，只换掉子单号，应返回 `FAIL technologyItem.code 与基线不符`，退出码 1。

```sh
python3 make_fixtures.py --emit replay | python3 -c '
import json, sys
p = json.load(sys.stdin)
p["consult"]["body"]["data"]["technologyItem"]["code"] = "SIBLING-002"
json.dump(p, sys.stdout)
' | python3 smoke.py --config qa.example.json --case consult --replay -
```

### 在已获授权的 QA 批次使用

1. 在当前脚本目录运行以下两条命令。把环境和样本基线留在仓库忽略的本机目录。

   ```sh
   mkdir -p ../../.local/gree-test-assets
   cp -n qa.example.json ../../.local/gree-test-assets/qa.json
   ```

2. 在副本中保留 QA 的 `environment` 和 `base_url`，按本次账号独立核实所选场景的 ID、号码、原始状态值及预期字段，填好后将 `sample_kind` 改为 `qa-baseline`。订单须指定含该单的稳定页和订单类型，抽样页大小限 1～100。该范围是脚本的采样限制。编码用 JSON 字符串，金额建议用十进制字符串。允许 `null` 表达该样本明确的空金额。合成模板会在联网前停止。
3. 通过项目现有 Token 入口取得并核实**同一 QA 商用管理端账号**的身份和角色，使用本次有效的完整 Authorization 头值，保留签发的类型和大小写。在 zsh 的隐藏输入处填入该值。[账号 Token 自助入口](../../context/tools.md#账号-token-分发)

   ```zsh
   read -rs 'GREE_QA_AUTHORIZATION?输入本次 QA Authorization（不回显）> '
   export GREE_QA_AUTHORIZATION
   python3 smoke.py --config ../../.local/gree-test-assets/qa.json --case consult --live
   unset GREE_QA_AUTHORIZATION
   ```

   `--case all` 在三组基线都已核实后使用。每项只发一个查询，连接目标限定为归档请求所用的 QA 主机，禁止跟随重定向。超时由 `timeout_seconds` 指定。工具仅打印模式、场景与断言结果，输出中不含业务响应、凭据或联系电话。用于审批或保存后验收时，另外核对流程记录及对应下游对象。[既有客户端 UI 读路径](../../ui-automation/runtime/README.md)

| 退出码 | 判定与处理 |
| --- | --- |
| 0 | 所选响应全部匹配基线。REPLAY 只代表离线校验。QA 表示本次指定查询匹配 |
| 1 | 至少一项断言不符，或 HTTP 200 的响应体格式错误。按场景核样本、版本和字段，区分产品问题与基线漂移 |
| 2 | 没有得到可判定的业务结果，例如凭据／配置缺失、路由或网络失败、指定页未找到订单。核真实 HTTP、身份和样本位置，再决定是否重测 |

## 2. 生成 72843 核价测试输入

生成器输出可直接粘贴到“AI 识别核价 → 粘贴核价资料”的文本，和独立核对用的类型、编码、数量表。编码取自 72843 资料中的用途示例，落地前先在当次商品目录确认可匹配。[输入生成器](make_fixtures.py) · [AI 核价采样与字段](../../requirements/72843/runs/20261123-qa-sampling.md)

```sh
python3 make_fixtures.py --emit pricing-valid
python3 make_fixtures.py --emit pricing-missing
python3 make_fixtures.py --emit pricing-expected
python3 make_fixtures.py --emit pricing-valid --before 8.2 --after 2.4
python3 make_fixtures.py --emit pricing-expected --before 8.2 --after 2.4
```

默认海绵同码 24→30 只增加 6，旧冷凝管删减 533、新码增加 510，另有一行参考机型。带缺编码蝶阀的方案应多一项待补，允许回填行数为 0。后两条命令是匹配的一对，海绵应删减 5.8。需留存材料时，将标准输出重定向到本次本机目录。核对页、回填后表单、提交后重开及同主单另一子单应分别留证。[AI-01～AI-03](../02_regression_and_edge_case_matrix.md#pricing-ai)

## 3. 复算 72838 个人超期

取本轮真实办理起点和本次清单统计时刻，均带 UTC 偏移。脚本先转上海本地日历，再累计普通工作日整日的秒数。用 `--holiday YYYY-MM-DD` 传入业务日历中的排除日期，可重复。未提供时仅排除周末。各岗上限为 `intake` 13050 秒、`commercial` 130500 秒、`technical` 78300 秒。当前规则未给出的岗位不设默认值。[计时脚本](overdue_clock.py) · [现行起点与时限](../../requirements/72838/README.md)

```sh
python3 overdue_clock.py --role intake --start 2026-11-27T21:00:00+08:00 --as-of 2026-11-30T00:39:00+08:00
python3 overdue_clock.py --role intake --start 2026-11-27T21:00:00+08:00 --as-of 2026-11-29T16:39:00Z
```

在普通周一的示例日历，两次均应为有效 **13140 秒**、超出 **90 秒**。精确到阈值时返回 `relative_to_limit=at`，实际提醒在阈值前后按分钟窗口验证。周一若被显式加入排除日，两例均只累计周五的 **10800 秒**。角色、轮次、是否在清单和页面如何显示余秒仍需用该岗位真实待办核实。

## 4. 核算销售审核“已排未完”

用同一统计时点、同一商品编码口径下的计划明细与销售审核展示值生成本地 JSON。字段布局可用下列第一条命令查看。脚本求和目标商品全部生产计划的 `production_scheduling_num − completed_quantity`，遇重复计划行或越界完工数会单独报错。[库存核对脚本](reconcile_stock.py) · [0830 库存取源](../../requirements/69974/sources/history-versions.md)

```sh
python3 make_fixtures.py --emit stock
python3 make_fixtures.py --emit stock | python3 reconcile_stock.py -
```

`commodity_code`、`plan_key`、`reported_unfinished` 是本地映射字段，分别填商品码、已确认的唯一生产计划行键、页面同刻展示数量。每条计划保留自己的商品码。核实所有分页和所属数据范围都齐全后才置 `complete=true`。已确认为空的目标集合且展示 0 可以通过。缺行、缺数据或抓取未完成时置 false，返回 2。明细 (8,3)、(5,5) 应得 5，同文件里其他商品 (9,0) 不参与。数值不符或源数据越界返回 1。ERP 账面库存、实际仓储预占和格销通报价额度各用自己的业务回执核对。
