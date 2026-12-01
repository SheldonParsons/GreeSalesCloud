"""按 72838 的销售公司规则，计算一个实际办理轮次截至统计时刻的有效秒数。"""

import argparse
from datetime import date, datetime, time, timedelta
import json
from zoneinfo import ZoneInfo


SHANGHAI = ZoneInfo("Asia/Shanghai")
LIMIT_SECONDS = {
    "intake": 3 * 3600 + 37 * 60 + 30,
    "commercial": 36 * 3600 + 15 * 60,
    "technical": 21 * 3600 + 45 * 60,
}


def instant(text):
    try:
        value = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("时间请用带偏移的 ISO 8601 格式") from exc
    if value.utcoffset() is None or value.microsecond:
        raise argparse.ArgumentTypeError("提供含 UTC 偏移且精确到秒的时间")
    return value.astimezone(SHANGHAI)


def effective_seconds(start, until, holidays):
    seconds = 0
    cursor = start
    while cursor < until:
        end = until
        if cursor.date() != until.date():
            end = datetime.combine(cursor.date() + timedelta(days=1), time.min, SHANGHAI)
        if cursor.weekday() < 5 and cursor.date() not in holidays:
            seconds += int(end.timestamp() - cursor.timestamp())
        cursor = end
    return seconds


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--role", choices=LIMIT_SECONDS, required=True)
    parser.add_argument("--start", type=instant, required=True, help="本轮进入岗位的真实事件时间")
    parser.add_argument("--as-of", type=instant, required=True, help="清单同次业务统计时刻")
    parser.add_argument("--holiday", type=date.fromisoformat, action="append", default=[],
                        help="需整日剔除的本地日期，可重复")
    args = parser.parse_args()
    if args.as_of < args.start:
        parser.error("统计时刻早于本轮起点")
    elapsed = effective_seconds(args.start, args.as_of, set(args.holiday))
    limit = LIMIT_SECONDS[args.role]
    print(json.dumps({
        "timezone": SHANGHAI.key, "role": args.role, "excluded_dates": sorted(set(map(str, args.holiday))),
        "effective_seconds": elapsed, "limit_seconds": limit,
        "overdue_seconds": max(0, elapsed - limit),
        "relative_to_limit": "before" if elapsed < limit else "at" if elapsed == limit else "after",
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
