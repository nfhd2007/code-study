# examples/hello.py

def greet(name: str) -> str:
    """返回问候语。"""
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet("world"))
