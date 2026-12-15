# 参考答案 11：collections 工具
from collections import Counter, deque, namedtuple

Point = namedtuple("Point", ["x", "y"])


def top_two(words: list) -> list:
    return Counter(words).most_common(2)


def rotate_queue(items: list, k: int) -> list:
    d = deque(items)
    d.rotate(k)
    return list(d)


def point_sum(p) -> int:
    return p.x + p.y


if __name__ == "__main__":
    assert top_two(["a", "b", "a", "c", "b", "a"]) == [("a", 3), ("b", 2)]
    assert rotate_queue([1, 2, 3, 4], 1) == [4, 1, 2, 3]
    assert rotate_queue([1, 2, 3], 2) == [2, 3, 1]
    assert point_sum(Point(3, 4)) == 7
    print("✅ 11 通过")
