# ============================================================
# 题目 19：CSV 读写（csv 模块 + io.StringIO）
# 知识点：csv.DictWriter、csv.DictReader、StringIO 内存读写
# 难度：⭐⭐⭐ 中级
# ------------------------------------------------------------
# 要求：
#   1. rows_to_csv(rows)：rows 是 [{"name":..., "score":...}, ...]，
#      用 DictWriter 写成 CSV 字符串（表头 name,score）。
#   2. csv_to_rows(text)：用 DictReader 把 CSV 字符串读回 list[dict]。
#   说明：这里用 io.StringIO 在内存里读写，不落地真实文件。
#
# 示例：
#   往返后姓名列表保持一致
# ============================================================

import csv
import io


def rows_to_csv(rows: list) -> str:
    # TODO: buf = io.StringIO(); w = csv.DictWriter(buf, fieldnames=["name", "score"])
    #       w.writeheader(); w.writerows(rows); return buf.getvalue()
    ...


def csv_to_rows(text: str) -> list:
    # TODO: buf = io.StringIO(text); return list(csv.DictReader(buf))
    ...


if __name__ == "__main__":
    rows = [{"name": "张三", "score": "85"}, {"name": "李四", "score": "90"}]
    back = csv_to_rows(rows_to_csv(rows))
    assert [r["name"] for r in back] == ["张三", "李四"]
    assert [r["score"] for r in back] == ["85", "90"]
    print("✅ 19 通过")
