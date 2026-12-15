# ============================================================
# 题目 08：可变参数 / 关键字参数 / lambda / 高阶函数
# 知识点：*args、**kwargs、lambda、filter、sorted(key=)
# 难度：⭐⭐ 中级
# ------------------------------------------------------------
# 要求：
#   1. sum_all(*nums)：任意多个数字求和，不传参数时返回 0。
#   2. build_profile(**info)：把关键字参数拼成 "k=v, k=v" 字符串，
#      按键名字典序排列，逗号 + 空格分隔。
#   3. filter_positive(nums)：用 filter + lambda 只保留正数。
#   4. sort_by_len(words)：用 sorted + lambda 按字符串长度升序排列。
#
# 示例：
#   sum_all(1, 2, 3)                  -> 6
#   build_profile(name="Tom", age=18)  -> "age=18, name=Tom"
#   filter_positive([-1, 2, -3, 4])    -> [2, 4]
#   sort_by_len(["a", "abc", "ab"])    -> ["a", "ab", "abc"]
# ============================================================


def sum_all(*nums) -> int:
    # TODO: 在这里实现
    ...


def build_profile(**info) -> str:
    # TODO: 先 sorted(info.items())，再拼接 f"{k}={v}"
    ...


def filter_positive(nums: list) -> list:
    # TODO: list(filter(lambda x: x > 0, nums))
    ...


def sort_by_len(words: list) -> list:
    # TODO: sorted(words, key=lambda w: len(w))
    ...


if __name__ == "__main__":
    assert sum_all(1, 2, 3) == 6
    assert sum_all() == 0
    assert build_profile(name="Tom", age=18) == "age=18, name=Tom"
    assert filter_positive([-1, 2, -3, 4]) == [2, 4]
    assert sort_by_len(["a", "abc", "ab"]) == ["a", "ab", "abc"]
    print("✅ 08 通过")
