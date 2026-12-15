# ============================================================
# 题目 06：字符串方法（split / join / 切片 / 回文）
# 知识点：split()、join()、切片 [::-1]、lower()、字符串索引
# 难度：⭐⭐ 入门
# ------------------------------------------------------------
# 要求：
#   1. reverse_words(s)：把句子里的单词顺序翻转，单词用空格连接。
#   2. mask_phone(s)：11 位手机号，保留前 3 位和后 4 位，中间 4 位换成 *。
#   3. is_palindrome(s)：忽略大小写，判断是否回文（正读反读一样）。
#
# 示例：
#   reverse_words("I love Python")   -> "Python love I"
#   mask_phone("13812345678")       -> "138****5678"
#   is_palindrome("Racecar")        -> True
#   is_palindrome("hello")          -> False
# ============================================================


def reverse_words(s: str) -> str:
    # TODO: split() 得到列表，[::-1] 翻转，再 join()
    ...


def mask_phone(s: str) -> str:
    # TODO: 前 3 位 + "****" + 后 4 位
    ...


def is_palindrome(s: str) -> bool:
    # TODO: lower() 后与切片反转比较
    ...


if __name__ == "__main__":
    assert reverse_words("I love Python") == "Python love I"
    assert mask_phone("13812345678") == "138****5678"
    assert is_palindrome("Racecar") is True
    assert is_palindrome("hello") is False
    print("✅ 06 通过")
