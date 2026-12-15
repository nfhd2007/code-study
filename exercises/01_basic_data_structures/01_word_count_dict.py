# ============================================================
# 题目 01：词频统计（字典 dict）
# 知识点：字典创建、取值与累加、dict.get()、遍历、大小写处理
# 难度：⭐ 入门
# ------------------------------------------------------------
# 要求：
#   写一个 word_count(text) 函数，统计字符串中每个单词出现的次数。
#   - 单词以空格分隔；
#   - 忽略大小写（Hello 与 hello 算同一个）；
#   - 返回字典，键是单词（小写），值是出现次数；
#   - 空字符串返回空字典。
#
# 示例：
#   word_count("a b a")            -> {"a": 2, "b": 1}
#   word_count("Hello hello World") -> {"hello": 2, "world": 1}
#
# 思路提示：
#   1. text.lower().split() 得到单词列表；
#   2. 用一个空字典 counts；
#   3. 每个单词用 counts[word] = counts.get(word, 0) + 1 累加；
#   4. 返回 counts。
#
# 自测：运行本文件，最后打印 “✅ 01 通过” 即完成。
# ============================================================


def word_count(text: str) -> dict:
    # TODO: 在这里实现
    ...


if __name__ == "__main__":
    assert word_count("a b a") == {"a": 2, "b": 1}
    assert word_count("Hello hello World") == {"hello": 2, "world": 1}
    assert word_count("") == {}
    print("✅ 01 通过")
