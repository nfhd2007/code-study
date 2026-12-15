# 参考答案 03：坐标距离与交换
import math


def distance(p1: tuple, p2: tuple) -> float:
    return round(math.hypot(p1[0] - p2[0], p1[1] - p2[1]), 2)


def swap(a, b):
    return b, a


if __name__ == "__main__":
    assert distance((0, 0), (3, 4)) == 5.0
    assert distance((1, 1), (4, 5)) == 5.0
    assert swap(1, 2) == (2, 1)
    x, y = swap(10, 20)
    assert (x, y) == (20, 10)
    print("✅ 03 通过")
