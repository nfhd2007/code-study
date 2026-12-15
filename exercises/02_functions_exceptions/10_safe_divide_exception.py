# ============================================================
# 题目 10：异常处理与自定义异常
# 知识点：try/except、捕获多种异常、raise、自定义异常类
# 难度：⭐⭐⭐ 中级
# ------------------------------------------------------------
# 要求：
#   1. 定义自定义异常类 InvalidAgeError，继承 Exception。
#   2. safe_divide(a, b)：返回 a / b；
#      若除零（ZeroDivisionError）或类型错误（TypeError），返回 None。
#   3. get_age(s)：把字符串转成整数年龄；
#      - 转不成整数 -> 抛 ValueError("年龄必须是整数")；
#      - 年龄不在 0~150 -> 抛 InvalidAgeError("年龄超出 0-150 范围")；
#      - 合法则返回整数年龄。
#
# 示例：
#   safe_divide(10, 2)  -> 5.0
#   safe_divide(10, 0)  -> None
#   safe_divide("x", 2) -> None
#   get_age("20")      -> 20
# ============================================================


class InvalidAgeError(Exception):
    # TODO: 自定义异常（可 pass，继承 Exception 即可）
    pass


def safe_divide(a, b):
    # TODO: try 里 return a / b，except (ZeroDivisionError, TypeError) 返回 None
    ...


def get_age(s: str) -> int:
    # TODO: int(s) 包 try/except；再判断范围，不合法 raise
    ...


if __name__ == "__main__":
    assert safe_divide(10, 2) == 5.0
    assert safe_divide(10, 0) is None
    assert safe_divide("x", 2) is None
    assert get_age("20") == 20

    # 非整数应抛 ValueError
    try:
        get_age("abc")
        assert False, "应当抛 ValueError"
    except ValueError:
        pass

    # 超范围应抛 InvalidAgeError
    try:
        get_age("200")
        assert False, "应当抛 InvalidAgeError"
    except InvalidAgeError:
        pass

    print("✅ 10 通过")
