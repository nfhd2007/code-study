# examples/fibonacci.py
"""
示例：实现斐波那契数列的递归与迭代版本，并提供简单 CLI
"""
import argparse
from typing import List


def fib_recursive(n: int) -> int:
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def fib_iterative(n: int) -> int:
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def list_fibs(n: int, mode: str = "iter") -> List[int]:
    res = []
    for i in range(n):
        res.append(fib_iterative(i) if mode == "iter" else fib_recursive(i))
    return res


def main():
    parser = argparse.ArgumentParser(description="Print first N Fibonacci numbers")
    parser.add_argument("n", type=int, help="how many numbers to print")
    parser.add_argument("--mode", choices=["iter", "rec"], default="iter", help="use iterative or recursive implementation")
    args = parser.parse_args()

    seq = list_fibs(args.n, mode="iter" if args.mode == "iter" else "rec")
    print(seq)


if __name__ == "__main__":
    main()
