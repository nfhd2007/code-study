# ============================================================
# 题目 17：日期时间进阶 —— timedelta 与格式化
# 知识点：datetime.strptime、strftime、timedelta、日期差
# 难度：⭐⭐⭐ 中级
# ------------------------------------------------------------
# 要求：
#   1. add_days(date_str, days)：输入 "YYYY-MM-DD"，返回加 days 天后的日期字符串。
#   2. days_between(d1, d2)：返回两个日期相差的天数（绝对值）。
#
# 示例：
#   add_days("2026-12-15", 10)      -> "2026-12-25"
#   days_between("2026-12-15", "2026-12-25") -> 10
# ============================================================

from datetime import datetime, timedelta


def add_days(date_str: str, days: int) -> str:
    # TODO: strptime 解析 -> + timedelta(days=days) -> strftime 回去
    ...


def days_between(d1: str, d2: str) -> int:
    # TODO: 解析两个日期，abs((b - a).days)
    ...


if __name__ == "__main__":
    assert add_days("2026-12-15", 10) == "2026-12-25"
    assert add_days("2026-12-31", 1) == "2027-01-01"
    assert days_between("2026-12-15", "2026-12-25") == 10
    print("✅ 17 通过")
