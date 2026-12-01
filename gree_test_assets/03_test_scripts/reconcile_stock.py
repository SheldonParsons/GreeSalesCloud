"""对 69974 同一统计快照，按商品码独立核算已排未完。输入为本机 JSON。"""

import argparse
from decimal import Context, Decimal, Inexact
import json
from pathlib import Path
import sys


def amount(value):
    if type(value) not in (str, int, Decimal):
        raise ValueError("数量缺失或类型错误")
    parsed = Decimal(value)
    if not parsed.is_finite():
        raise ValueError("数量须有限")
    return parsed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", help="商品范围及同刻计划明细的 JSON，用 - 从标准输入读取")
    args = parser.parse_args()
    try:
        raw = sys.stdin.buffer.read() if args.snapshot == "-" else Path(args.snapshot).read_bytes()
        data = json.loads(raw, parse_float=Decimal)
        target = data["commodity_code"]
        if not isinstance(target, str) or not target.strip() or data["complete"] is not True:
            raise ValueError("目标编码或全量快照标记不完整")
        if not isinstance(data["plans"], list):
            raise ValueError("缺少全量生产计划")
        reported = amount(data["reported_unfinished"])
        seen = set()
        arithmetic = Context(prec=80)
        arithmetic.traps[Inexact] = True  # 精度不足时要求补核，避免静默舍入。
        total = Decimal(0)
        for row in data["plans"]:
            code = row["commodity_code"]
            if not isinstance(code, str) or not code.strip():
                raise ValueError("无法确定计划行所属商品")
            if code != target:
                continue
            key = row["plan_key"]
            if not isinstance(key, str) or not key.strip():
                raise ValueError("计划行缺少已核实的唯一键")
            if key in seen:
                print("FAIL 同一商品的快照出现重复计划行，不能重复累计")
                return 1
            seen.add(key)
            planned, completed = amount(row["production_scheduling_num"]), amount(row["completed_quantity"])
            if planned < 0 or completed < 0 or completed > planned:
                print("FAIL 源数量越界，请核对该计划的 ERP／BI 回流")
                return 1
            total = arithmetic.add(total, arithmetic.subtract(planned, completed))
        match = total == reported
        print(f"{'PASS' if match else 'FAIL'} 计划数={len(seen)} 计算已排未完={total} 展示值={reported}")
        return 0 if match else 1
    except (OSError, ValueError, TypeError, KeyError, ArithmeticError):
        print("BLOCKED 缺少同刻、完整且可解析的计划及展示值", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
