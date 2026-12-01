"""对照已知业务样本检查管理端三项只读响应。支持离线回放与 QA。"""

import argparse
from collections import Counter
from decimal import Decimal, InvalidOperation
from http.client import HTTPException
import json
import os
from pathlib import Path
import sys
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener


QA = "https://qasalescloud.gree.com"
ROUTES = {
    "consult": "/gateway/gree-business-order-consult/consult-api/v1/manager/consultTechnology/detail/{id}",
    "material": "/gateway/gree-cos-commodity/admin-api/v1/commodityModelNonstandardPoint/view/{id}",
    "order": "/gateway/gree-business-order-order/order-api/v1/manager/orderInfo/page",
}
MAX_BYTES = 4 * 1024 * 1024


class Blocked(Exception):
    """缺运行条件，未能判定业务结果。"""


class Mismatch(Exception):
    """已得到响应，与该样本的契约或基线不符。"""


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def parse_json(raw):
    def invalid_number(_):
        raise ValueError("非有限 JSON 数字")
    return json.loads(raw, parse_float=Decimal, parse_constant=invalid_number)


def load_json(path):
    raw = sys.stdin.buffer.read() if path == "-" else Path(path).read_bytes()
    return parse_json(raw)


def number(value):
    if not isinstance(value, (str, int, Decimal)) or isinstance(value, bool):
        raise ValueError("需要十进制数")
    result = Decimal(str(value))
    if not result.is_finite():
        raise ValueError("需要有限数")
    return result


def materials(rows):
    if not isinstance(rows, list):
        raise ValueError("物料明细须为数组")
    entries = Counter()
    for row in rows:
        code = row["materialCode"]
        if not isinstance(code, str) or not code.strip():
            raise ValueError("物料编码须为非空文本")
        entries[code, number(row["quantity"])] += 1
    return entries


def check_config(config, names, live):
    if config["environment"] != "qa" or config["base_url"] != QA:
        raise Blocked("环境或地址与收录的 QA 契约不一致")
    if type(config["timeout_seconds"]) is not int or not 1 <= config["timeout_seconds"] <= 60:
        raise Blocked("timeout_seconds 需为 1 至 60 的整数秒")
    if live and config["sample_kind"] != "qa-baseline":
        raise Blocked("在线模式需要已核实的 QA 业务基线")
    for name in names:
        case = config[name]
        if type(case["id"]) is not int or case["id"] <= 0:
            raise Blocked(f"{name} 需要正整数记录 ID")
        fields = {"consult": ["main_code", "child_code"],
                  "material": ["commodity_code", "production_code"],
                  "order": ["code", "order_type"]}[name]
        if any(not isinstance(case[k], str) or not case[k].strip() for k in fields):
            raise Blocked(f"{name} 缺少用于核对的编码")
        statuses = {"consult": ["status"], "material": ["config_status", "status"],
                    "order": ["order_status"]}[name]
        if any(type(case[k]) not in (str, int) or case[k] == "" for k in statuses):
            raise Blocked(f"{name} 需要基线中的原始状态值")
        if name == "material":
            materials(case["add_materials"])
            materials(case["reduce_materials"])
        if name == "order":
            if type(case["page"]) is not int or case["page"] <= 0:
                raise Blocked("订单基线页码需为正整数")
            if type(case["size"]) is not int or not 1 <= case["size"] <= 100:
                raise Blocked("单次冒烟抽样页大小限 1 至 100")
            for key in ("total_amount", "actual_payment_amount"):
                if case[key] is not None:
                    number(case[key])


def fetch(name, case, timeout, authorization):
    url = QA + ROUTES[name].format(id=case["id"])
    headers = {"Accept": "application/json", "Authorization": authorization}
    body = None
    if name == "order":
        body = json.dumps({"page": case["page"], "size": case["size"],
                           "orderType": case["order_type"]}).encode()
        headers["Content-Type"] = "application/json"
    request = Request(url, data=body, headers=headers)
    try:
        with build_opener(NoRedirect()).open(request, timeout=timeout) as response:
            if response.status != 200:
                return {"http_status": response.status}
            raw = response.read(MAX_BYTES + 1)
            if len(raw) > MAX_BYTES:
                raise Blocked("响应超过冒烟读取上限 4 MiB")
            return {"http_status": response.status, "body": parse_json(raw)}
    except HTTPError as error:
        with error:
            return {"http_status": error.code}
    except (URLError, OSError, HTTPException) as error:
        raise Blocked("网络、TLS 或读取超时，未取得完整响应") from error


def equal(actual, expected, field):
    if type(actual) is not type(expected) or actual != expected:
        raise Mismatch(f"{field} 与基线不符")


def verify(name, case, envelope):
    http = envelope["http_status"]
    if type(http) is not int:
        raise ValueError("HTTP 状态无效")
    if http != 200:
        raise Blocked(f"HTTP {http}，未取得可核对的业务数据")
    body = envelope["body"]
    equal(body["code"], "00000", "code")
    data = body["data"]
    if name == "consult":
        main, child = data["consultTechnology"], data["technologyItem"]
        equal(main["id"], case["id"], "consultTechnology.id")
        equal(main["code"], case["main_code"], "consultTechnology.code")
        equal(main["status"], case["status"], "consultTechnology.status")
        equal(child["code"], case["child_code"], "technologyItem.code")
        equal(child["consultTechnologyId"], main["id"], "technologyItem.consultTechnologyId")
    elif name == "material":
        for field, key in [("id", "id"), ("commodityCode", "commodity_code"),
                           ("productionCode", "production_code"), ("configStatus", "config_status"),
                           ("status", "status")]:
            equal(data[field], case[key], field)
        for field, key in [("addMaterials", "add_materials"), ("reduceMaterials", "reduce_materials")]:
            equal(materials(data[field]), materials(case[key]), field)
    else:
        equal(data["current"], case["page"], "data.current")
        if not isinstance(data["records"], list):
            raise ValueError("订单 records 须为数组")
        matches = [row for row in data["records"]
                   if row["code"] == case["code"] or row["id"] == case["id"]]
        if not matches:
            raise Blocked("指定页未命中基线订单，核对账号、页码与样本位置")
        equal(len(matches), 1, "同号或同 ID 订单行数")
        row = matches[0]
        for field, key in [("id", "id"), ("code", "code"), ("orderStatus", "order_status")]:
            equal(row[field], case[key], field)
        for field, key in [("totalAmount", "total_amount"), ("actualPaymentAmount", "actual_payment_amount")]:
            actual, expected = row[field], case[key]
            if actual is None or expected is None:
                equal(actual, expected, field)
            else:
                equal(number(actual), number(expected), field)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, help="本地期望基线 JSON")
    parser.add_argument("--case", choices=[*ROUTES, "all"], default="all")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--live", action="store_true", help="在 QA 读取所选样本")
    mode.add_argument("--replay", metavar="FILE", help="离线响应包，用 - 从标准输入读取")
    args = parser.parse_args()
    names = list(ROUTES) if args.case == "all" else [args.case]
    try:
        config = load_json(args.config)
        check_config(config, names, args.live)
        bundle = load_json(args.replay) if args.replay else {}
        if args.replay and (not isinstance(bundle, dict) or any(k not in bundle for k in names)):
            raise Blocked("回放包缺少所选场景")
        authorization = os.environ.get("GREE_QA_AUTHORIZATION", "") if args.live else ""
        if args.live and (not authorization.strip() or not authorization.isascii()
                          or any(ord(c) < 32 or ord(c) == 127 for c in authorization)):
            raise Blocked("缺少有效格式的 QA Authorization 请求头")
    except Blocked as error:
        print(f"BLOCKED {error}", file=sys.stderr)
        return 2
    except (OSError, ValueError, TypeError, KeyError, InvalidOperation):
        print("BLOCKED 配置或回放文件不可读，或字段格式错误", file=sys.stderr)
        return 2

    results = []
    for name in names:
        try:
            case = config[name]
            envelope = fetch(name, case, config["timeout_seconds"], authorization) if args.live else bundle[name]
            verify(name, case, envelope)
            result, detail = "PASS", "目标标识、状态及场景字段匹配"
        except Blocked as error:
            result, detail = "BLOCKED", str(error)
        except Mismatch as error:
            result, detail = "FAIL", str(error)
        except (ValueError, TypeError, KeyError, InvalidOperation):
            result, detail = "FAIL", "响应非有效 JSON，或字段缺失、类型错误"
        results.append(result)
        print(f"{'QA' if args.live else 'REPLAY'} {name} {result}  {detail}")
    return 1 if "FAIL" in results else 2 if "BLOCKED" in results else 0


if __name__ == "__main__":
    sys.exit(main())
