# 参考答案 15：正则表达式
import re


def is_phone(s: str) -> bool:
    return bool(re.fullmatch(r"1[3-9]\d{9}", s))


def is_email(s: str) -> bool:
    return bool(re.fullmatch(r"[\w.]+@[\w.]+\.\w+", s))


def extract_hashtags(s: str) -> list:
    return re.findall(r"#(\w+)", s)


if __name__ == "__main__":
    assert is_phone("13812345678") is True
    assert is_phone("12345678901") is False
    assert is_email("test@example.com") is True
    assert extract_hashtags("今天 #Python 和 #Java 学习") == ["Python", "Java"]
    print("✅ 15 通过")
