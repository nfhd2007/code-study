# ============================================================
# 题目 20：密码哈希（hashlib）
# 知识点：hashlib.sha256、encode、hexdigest、摘要比对
# 难度：⭐⭐ 中级
# ------------------------------------------------------------
# 要求：
#   1. hash_password(pwd)：返回密码的 SHA256 十六进制摘要字符串。
#   2. verify(pwd, digest)：判断密码摘要是否与给定 digest 一致。
#   注意：实际项目中密码还应加盐，这里先掌握哈希基本用法。
#
# 示例：
#   verify("123456", hash_password("123456")) -> True
#   verify("123456", hash_password("xxxxxx")) -> False
# ============================================================

import hashlib


def hash_password(pwd: str) -> str:
    # TODO: hashlib.sha256(pwd.encode()).hexdigest()
    ...


def verify(pwd: str, digest: str) -> bool:
    # TODO: hash_password(pwd) == digest
    ...


if __name__ == "__main__":
    d = hash_password("123456")
    assert verify("123456", d) is True
    assert verify("123456", hash_password("xxxxxx")) is False
    assert len(d) == 64   # SHA256 摘要为 64 位十六进制
    print("✅ 20 通过")
