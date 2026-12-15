# ============================================================
# 题目 11：collections 工具（Counter / deque / namedtuple）
# 知识点：Counter 计数与 most_common、deque 旋转、namedtuple
# 难度：⭐⭐⭐ 中级
# ------------------------------------------------------------
# 要求：
#   1. top_two(words)：用 Counter 返回出现次数最多的前两个单词，
#      格式为 [(单词, 次数), ...]（most_common(2)）。
#   2. rotate_queue(items, k)：用 deque 把队列向右旋转 k 步，再转回列表。
#   3. 用 namedtuple 定义 Point(x, y)；point_sum(p) 返回 x + y。
#
# 示例：
#   top_two(["a", "b", "a", "c", "b", "a"]) -> [("a", 3), ("b", 2)]
#   rotate_queue([1, 2, 3, 4], 1)            -> [4, 1, 2, 3]
#   point_sum(Point(3, 4))                    -> 7
# ============================================================

from collections import Counter, deque, namedtuple

Point = namedtuple("Point", ["x", "y"])


def top_two(words: list) -> list:
    # TODO: Counter(words).most_common(2)
    ...


def rotate_queue(items: list, k: int) -> list:
    # TODO: d = deque(items); d.rotate(k); return list(d)
    ...


def point_sum(p) -> int:
    # TODO: return p.x + p.y
    ...


if __name__ == "__main__":
    assert top_two(["a", "b", "a", "c", "b", "a"]) == [("a", 3), ("b", 2)]
    assert rotate_queue([1, 2, 3, 4], 1) == [4, 1, 2, 3]
    assert rotate_queue([1, 2, 3], 2) == [2, 3, 1]
    assert point_sum(Point(3, 4)) == 7
    print("✅ 11 通过")
