# ============================================================
# 题目 16：JSON 序列化与反序列化
# 知识点：json.dumps、json.loads、ensure_ascii、中文支持
# 难度：⭐⭐⭐ 中级
# ------------------------------------------------------------
# 要求：
#   1. to_json(obj)：把字典转成 JSON 字符串，缩进 2 格，中文不转义。
#   2. from_json(s)：把 JSON 字符串转回字典。
#
# 示例：
#   往返转换 from_json(to_json({"a": 1, "中文": "你好"})) 与原字典相等
# ============================================================

import json


def to_json(obj: dict) -> str:
    # TODO: json.dumps(obj, ensure_ascii=False, indent=2)
    ...


def from_json(s: str) -> dict:
    # TODO: json.loads(s)
    ...


if __name__ == "__main__":
    data = {"a": 1, "中文": "你好"}
    assert from_json(to_json(data)) == data
    assert "你好" in to_json(data)   # 中文未被转义成 \uXXXX
    print("✅ 16 通过")
