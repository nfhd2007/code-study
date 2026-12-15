# 参考答案 14：装饰器
import functools


def log_call(fn):
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        print(f"调用 {fn.__name__}")
        return fn(*args, **kwargs)
    return wrapper


@log_call
def add(a, b):
    return a + b


if __name__ == "__main__":
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    print("✅ 14 通过")
