# 参考答案 02：及格名单按分数排序
def passed_students(grades: dict) -> list:
    ordered = sorted(grades.items(), key=lambda x: x[1], reverse=True)
    return [name for name, score in ordered if score >= 60]


if __name__ == "__main__":
    assert passed_students({"张三": 85, "李四": 55, "王五": 90}) == ["王五", "张三"]
    assert passed_students({"赵六": 59}) == []
    assert passed_students({}) == []
    print("✅ 02 通过")
