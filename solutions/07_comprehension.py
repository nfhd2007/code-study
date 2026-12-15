# 参考答案 07：推导式
def square_evens(nums: list) -> list:
    return [x * x for x in nums if x % 2 == 0]


def len_map(words: list) -> dict:
    return {w: len(w) for w in words}


def unique_lower(words: list) -> set:
    return {w.lower() for w in words}


if __name__ == "__main__":
    assert square_evens([1, 2, 3, 4]) == [4, 16]
    assert len_map(["hi", "hello"]) == {"hi": 2, "hello": 5}
    assert unique_lower(["Aa", "aa", "Bb"]) == {"aa", "bb"}
    print("✅ 07 通过")
