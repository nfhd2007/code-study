# 参考答案 17：日期时间进阶
from datetime import datetime, timedelta


def add_days(date_str: str, days: int) -> str:
    d = datetime.strptime(date_str, "%Y-%m-%d")
    return (d + timedelta(days=days)).strftime("%Y-%m-%d")


def days_between(d1: str, d2: str) -> int:
    a = datetime.strptime(d1, "%Y-%m-%d")
    b = datetime.strptime(d2, "%Y-%m-%d")
    return abs((b - a).days)


if __name__ == "__main__":
    assert add_days("2026-12-15", 10) == "2026-12-25"
    assert add_days("2026-12-31", 1) == "2027-01-01"
    assert days_between("2026-12-15", "2026-12-25") == 10
    print("✅ 17 通过")
