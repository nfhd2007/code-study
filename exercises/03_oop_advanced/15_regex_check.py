# ============================================================
# 题目 15：正则表达式 —— 手机号 / 邮箱 / 话题提取
# 知识点：re.fullmatch、re.findall、字符集、量词
# 难度：⭐⭐⭐⭐ 进阶
# ------------------------------------------------------------
# 要求：
#   1. is_phone(s)：是否为 11 位手机号（1 开头，第二位 3~9，其余 9 位数字）。
#   2. is_email(s)：简单邮箱校验，形如 name@domain.xxx。
#   3. extract_hashtags(s)：提取字符串中所有 #话题 的话题文字（不含 #）。
#
# 示例：
#   is_phone("13812345678")  -> True
#   is_phone("12345678901")  -> False
#   is_email("test@example.com") -> True
#   extract_hashtags("今天 #Python 和 #Java 学习") -> ["Python", "Java"]
# ============================================================

import re


def is_phone(s: str) -> bool:
    # TODO: re.fullmatch(r"1[3-9]\d{9}", s)，bool() 包起来
    ...


def is_email(s: str) -> bool:
    # TODO: 简单规则 [\w.]+@[\w.]+\.\w+
    ...


def extract_hashtags(s: str) -> list:
    # TODO: re.findall(r"#(\w+)", s)
    ...


if __name__ == "__main__":
    assert is_phone("13812345678") is True
    assert is_phone("12345678901") is False
    assert is_email("test@example.com") is True
    assert extract_hashtags("今天 #Python 和 #Java 学习") == ["Python", "Java"]
    print("✅ 15 通过")
