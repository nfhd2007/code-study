# 参考答案 06：字符串方法
def reverse_words(s: str) -> str:
    return " ".join(s.split()[::-1])


def mask_phone(s: str) -> str:
    return s[:3] + "****" + s[-4:]


def is_palindrome(s: str) -> bool:
    t = s.lower()
    return t == t[::-1]


if __name__ == "__main__":
    assert reverse_words("I love Python") == "Python love I"
    assert mask_phone("13812345678") == "138****5678"
    assert is_palindrome("Racecar") is True
    assert is_palindrome("hello") is False
    print("✅ 06 通过")
