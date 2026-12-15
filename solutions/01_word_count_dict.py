# 参考答案 01：词频统计（建议先自己做，再对照）
def word_count(text: str) -> dict:
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


if __name__ == "__main__":
    assert word_count("a b a") == {"a": 2, "b": 1}
    assert word_count("Hello hello World") == {"hello": 2, "world": 1}
    assert word_count("") == {}
    print("✅ 01 通过")
