# 参考答案 04：共同好友（交 / 并 / 差集）
def common_friends(a: list, b: list) -> set:
    return set(a) & set(b)


def unique_all(a: list, b: list) -> set:
    return set(a) | set(b)


def only_a(a: list, b: list) -> set:
    return set(a) - set(b)


if __name__ == "__main__":
    assert common_friends(["A", "B"], ["B", "C"]) == {"B"}
    assert unique_all(["A", "A", "B"], ["B", "C"]) == {"A", "B", "C"}
    assert only_a(["A", "B"], ["B", "C"]) == {"A"}
    print("✅ 04 通过")
