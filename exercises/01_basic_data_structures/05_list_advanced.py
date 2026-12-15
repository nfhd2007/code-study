# ============================================================
# 题目 05：列表进阶操作（切片 / 排序 / 插入 / 删除）
# 知识点：切片 [:n]、sorted(key=)、list.insert、列表推导式过滤
# 难度：⭐⭐ 入门
# ------------------------------------------------------------
# 要求（每个函数都返回新列表，不修改原列表）：
#   1. first_n(lst, n)：返回前 n 个元素（切片）。
#   2. sort_abs(lst)：按绝对值从小到大排序，返回新列表。
#   3. insert_at(lst, index, value)：在 index 位置插入 value，返回新列表。
#   4. remove_all(lst, value)：删除所有等于 value 的元素，返回新列表。
#
# 示例：
#   first_n([1, 2, 3, 4], 2)        -> [1, 2]
#   sort_abs([-5, 1, -2, 3])        -> [1, -2, 3, -5]
#   insert_at([1, 3], 1, 2)         -> [1, 2, 3]
#   remove_all([1, 2, 2, 3], 2)     -> [1, 3]
# ============================================================


def first_n(lst: list, n: int) -> list:
    # TODO: 在这里实现
    ...


def sort_abs(lst: list) -> list:
    # TODO: 在这里实现（提示：sorted(lst, key=abs)）
    ...


def insert_at(lst: list, index: int, value) -> list:
    # TODO: 先复制原列表，再 insert
    ...


def remove_all(lst: list, value) -> list:
    # TODO: 列表推导式过滤
    ...


if __name__ == "__main__":
    assert first_n([1, 2, 3, 4], 2) == [1, 2]
    assert sort_abs([-5, 1, -2, 3]) == [1, -2, 3, -5]
    assert insert_at([1, 3], 1, 2) == [1, 2, 3]
    assert remove_all([1, 2, 2, 3], 2) == [1, 3]
    print("✅ 05 通过")
