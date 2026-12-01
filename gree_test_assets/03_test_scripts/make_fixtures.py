"""生成离线接口响应，或可粘贴到 72843 核价窗口的材料和对照清单。"""

import argparse
import json
from decimal import Decimal, InvalidOperation, localcontext


def replay():
    # 合成原始报文。保留服务端命名、空值和字符串金额，独立于冒烟断言。
    payloads = {
        "consult": {
            "consultTechnology": {"id": 910001, "code": "TEST-20261201-JS", "status": 7},
            "technologyItem": {
                "id": 911001, "code": "TEST-20261201-JS-001", "consultTechnologyId": 910001
            },
        },
        "material": {
            "id": 920001, "commodityCode": "TEST-MODEL-01", "productionCode": "0007QA",
            "configStatus": 1, "status": 2, "addMaterials": [],
            "reduceMaterials": [{"materialCode": "000035A", "quantity": 2}],
        },
        "order": {
            "current": 1, "size": 20, "pages": 1, "total": 2,
            "records": [
                {"id": 930002, "code": "TEST-ORDER-02", "orderStatus": 3,
                 "totalAmount": "0.31", "actualPaymentAmount": "0.00"},
                {"id": 930001, "code": "TEST-ORDER-01", "orderStatus": 3,
                 "totalAmount": "0.30", "actualPaymentAmount": None},
            ],
        },
    }
    return {name: {"http_status": 200, "body": {"code": "00000", "data": data}}
            for name, data in payloads.items()}


def quantity(text):
    # 限制这个文本生成器的输入规模，避免极大指数膨胀为巨型粘贴文本。
    if len(text) > 24 or not text.isascii() or not text.replace(".", "", 1).isdigit():
        raise argparse.ArgumentTypeError("用不超过 24 个字符的非负十进制数填写数量")
    try:
        return Decimal(text)
    except InvalidOperation as exc:
        raise argparse.ArgumentTypeError("数量格式无效") from exc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", required=True, choices=[
        "replay", "stock", "pricing-valid", "pricing-missing", "pricing-expected",
    ])
    parser.add_argument("--before", type=quantity, default=Decimal("24"))
    parser.add_argument("--after", type=quantity, default=Decimal("30"))
    args = parser.parse_args()
    if args.emit == "replay":
        print(json.dumps(replay(), ensure_ascii=False, indent=2))
        return
    if args.emit == "stock":
        print(json.dumps({
            "commodity_code": "TEST-SKU-A", "complete": True, "reported_unfinished": "5",
            "plans": [
                {"plan_key": "P1", "commodity_code": "TEST-SKU-A",
                 "production_scheduling_num": 8, "completed_quantity": 3},
                {"plan_key": "P2", "commodity_code": "TEST-SKU-A",
                 "production_scheduling_num": 5, "completed_quantity": 5},
                {"plan_key": "P3", "commodity_code": "TEST-SKU-B",
                 "production_scheduling_num": 9, "completed_quantity": 0},
            ],
        }, ensure_ascii=False, indent=2))
        return
    if args.before == args.after:
        parser.error("这组样例需要有明确增减，调整前后数量须不同")

    description = (
        "需核价型号 GCM620，参考成品生产用编码 LL0500721020，参考数量 1 台。\n"
        f"海绵生产用编码 1220821912，原用 {args.before:f} 根，改为 {args.after:f} 根，"
        "同一编码按净变化核价。\n"
        "冷凝管更换编码，删减旧物料 035034060015 共 533 根，"
        "增加新物料 03503406001104 共 510 根。"
    )
    if args.emit == "pricing-valid":
        print(description)
    elif args.emit == "pricing-missing":
        print(description + "\n另增加蝶阀 1 件，生产用编码待补。")
    else:
        with localcontext() as context:
            context.prec = 50
            delta = args.after - args.before
        direction = "增加物料" if delta > 0 else "删减物料"
        rows = [
            ["参考机型", "LL0500721020", "1"],
            [direction, "1220821912", format(abs(delta), "f")],
            ["删减物料", "035034060015", "533"],
            ["增加物料", "03503406001104", "510"],
        ]
        print(json.dumps({"列": ["类型", "生产用编码", "数量"], "完整方案应识别": rows,
                          "缺编码方案": {"待补项": "蝶阀", "允许回填行数": 0}},
                         ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
