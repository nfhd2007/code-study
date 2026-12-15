# 参考答案 08：可变参数 / 关键字参数 / lambda / 高阶函数
def sum_all(*nums) -> int:
    return sum(nums)


def build_profile(**info) -> str:
    return ", ".join(f"{k}={v}" for k, v in sorted(info.items()))


def filter_positive(nums: list) -> list:
    return list(filter(lambda x: x > 0, nums))


def sort_by_len(words: list) -> list:
    return sorted(words, key=lambda w: len(w))


if __name__ == "__main__":
    assert sum_all(1, 2, 3) == 6
    assert sum_all() == 0
    assert build_profile(name="Tom", age=18) == "age=18, name=Tom"
    assert filter_positive([-1, 2, -3, 4]) == [2, 4]
    assert sort_by_len(["a", "abc", "ab"]) == ["a", "ab", "abc"]
    print("✅ 08 通过")
