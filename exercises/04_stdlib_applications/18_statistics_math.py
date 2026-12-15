# ============================================================
# 题目 18：统计与数学（statistics / math）
# 知识点：statistics.mean、statistics.median、math.hypot
# 难度：⭐⭐ 中级
# ------------------------------------------------------------
# 要求：
#   1. mean_median(nums)：返回 (均值, 中位数) 元组，用 statistics 模块。
#   2. hypotenuse(a, b)：直角三角形两直角边，求斜边，round(..., 2)。
#
# 示例：
#   mean_median([1, 2, 3, 4, 5]) -> (3, 3)
#   hypotenuse(3, 4)             -> 5.0
# ============================================================

import statistics
import math


def mean_median(nums: list) -> tuple:
    # TODO: return statistics.mean(nums), statistics.median(nums)
    ...


def hypotenuse(a: float, b: float) -> float:
    # TODO: round(math.hypot(a, b), 2)
    ...


if __name__ == "__main__":
    assert mean_median([1, 2, 3, 4, 5]) == (3, 3)
    assert mean_median([1, 2, 3, 4]) == (2.5, 2.5)
    assert hypotenuse(3, 4) == 5.0
    print("✅ 18 通过")
