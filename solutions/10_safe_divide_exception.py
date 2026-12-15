# 参考答案 10：异常处理与自定义异常
class InvalidAgeError(Exception):
    pass


def safe_divide(a, b):
    try:
        return a / b
    except (ZeroDivisionError, TypeError):
        return None


def get_age(s: str) -> int:
    try:
        age = int(s)
    except ValueError:
        raise ValueError("年龄必须是整数")
    if not (0 <= age <= 150):
        raise InvalidAgeError("年龄超出 0-150 范围")
    return age


if __name__ == "__main__":
    assert safe_divide(10, 2) == 5.0
    assert safe_divide(10, 0) is None
    assert safe_divide("x", 2) is None
    assert get_age("20") == 20

    try:
        get_age("abc")
        assert False, "应当抛 ValueError"
    except ValueError:
        pass

    try:
        get_age("200")
        assert False, "应当抛 InvalidAgeError"
    except InvalidAgeError:
        pass

    print("✅ 10 通过")
