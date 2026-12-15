# ============================================================
# 题目 07：推导式（列表 / 字典 / 集合推导式）
# 知识点：列表推导式、字典推导式、集合推导式、过滤条件
# 难度：⭐⭐ 入门
# ------------------------------------------------------------
# 要求：
#   1. square_evens(nums)：列表推导式，只保留偶数并求平方。
#   2. len_map(words)：字典推导式，把单词映射成它的长度。
#   3. unique_lower(words)：集合推导式，转小写并去重。
#
# 示例：
#   square_evens([1, 2, 3, 4])      -> [4, 16]
#   len_map(["hi", "hello"])        -> {"hi": 2, "hello": 5}
#   unique_lower(["Aa", "aa", "Bb"]) -> {"aa", "bb"}
# ============================================================


def square_evens(nums: list) -> list:
    # TODO: [x*x for x in nums if ...]
    ...


def len_map(words: list) -> dict:
    # TODO: {w: len(w) for w in words}
    ...


def unique_lower(words: list) -> set:
    # TODO: {w.lower() for w in words}
    ...


if __name__ == "__main__":
    assert square_evens([1, 2, 3, 4]) == [4, 16]
    assert len_map(["hi", "hello"]) == {"hi": 2, "hello": 5}
    assert unique_lower(["Aa", "aa", "Bb"]) == {"aa", "bb"}
    print("✅ 07 通过")
