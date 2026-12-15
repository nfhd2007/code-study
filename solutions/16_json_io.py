# 参考答案 16：JSON 序列化与反序列化
import json


def to_json(obj: dict) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2)


def from_json(s: str) -> dict:
    return json.loads(s)


if __name__ == "__main__":
    data = {"a": 1, "中文": "你好"}
    assert from_json(to_json(data)) == data
    assert "你好" in to_json(data)
    print("✅ 16 通过")
