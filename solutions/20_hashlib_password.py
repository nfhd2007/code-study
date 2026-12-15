# 参考答案 20：密码哈希
import hashlib


def hash_password(pwd: str) -> str:
    return hashlib.sha256(pwd.encode()).hexdigest()


def verify(pwd: str, digest: str) -> bool:
    return hash_password(pwd) == digest


if __name__ == "__main__":
    d = hash_password("123456")
    assert verify("123456", d) is True
    assert verify("123456", hash_password("xxxxxx")) is False
    assert len(d) == 64
    print("✅ 20 通过")
