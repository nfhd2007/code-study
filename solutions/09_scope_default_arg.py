# 参考答案 09：默认参数陷阱
def append_item(item, lst=None) -> list:
    if lst is None:
        lst = []
    lst.append(item)
    return lst


if __name__ == "__main__":
    assert append_item(1) == [1]
    assert append_item(2) == [2]
    assert append_item(1, [9]) == [9, 1]
    print("✅ 09 通过")
