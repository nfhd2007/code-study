# 参考答案 05：列表进阶操作
def first_n(lst: list, n: int) -> list:
    return lst[:n]


def sort_abs(lst: list) -> list:
    return sorted(lst, key=abs)


def insert_at(lst: list, index: int, value) -> list:
    r = lst[:]
    r.insert(index, value)
    return r


def remove_all(lst: list, value) -> list:
    return [x for x in lst if x != value]


if __name__ == "__main__":
    assert first_n([1, 2, 3, 4], 2) == [1, 2]
    assert sort_abs([-5, 1, -2, 3]) == [1, -2, 3, -5]
    assert insert_at([1, 3], 1, 2) == [1, 2, 3]
    assert remove_all([1, 2, 2, 3], 2) == [1, 3]
    print("✅ 05 通过")
