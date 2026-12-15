# 参考答案 13：生成器斐波那契
def fib_generator(n: int):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


if __name__ == "__main__":
    assert list(fib_generator(7)) == [0, 1, 1, 2, 3, 5, 8]
    assert list(fib_generator(0)) == []
    print("✅ 13 通过")
