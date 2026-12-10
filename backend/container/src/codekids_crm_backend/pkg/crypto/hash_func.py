from hashlib import sha256
import hmac


def hash_function(data: str) -> str:
    return sha256(data.encode("utf-8")).hexdigest()


def hash_verify(hash1: str, hash2: str) -> bool:
    return hmac.compare_digest(hash1, hash2)