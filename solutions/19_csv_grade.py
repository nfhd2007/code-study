# 参考答案 19：CSV 读写
import csv
import io


def rows_to_csv(rows: list) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=["name", "score"])
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def csv_to_rows(text: str) -> list:
    buf = io.StringIO(text)
    return list(csv.DictReader(buf))


if __name__ == "__main__":
    rows = [{"name": "张三", "score": "85"}, {"name": "李四", "score": "90"}]
    back = csv_to_rows(rows_to_csv(rows))
    assert [r["name"] for r in back] == ["张三", "李四"]
    assert [r["score"] for r in back] == ["85", "90"]
    print("✅ 19 通过")
