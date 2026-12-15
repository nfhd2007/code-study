# 参考答案 18：统计与数学
import statistics
import math


def mean_median(nums: list) -> tuple:
    return statistics.mean(nums), statistics.median(nums)


def hypotenuse(a: float, b: float) -> float:
    return round(math.hypot(a, b), 2)


if __name__ == "__main__":
    assert mean_median([1, 2, 3, 4, 5]) == (3, 3)
    assert mean_median([1, 2, 3, 4]) == (2.5, 2.5)
    assert hypotenuse(3, 4) == 5.0
    print("✅ 18 通过")
