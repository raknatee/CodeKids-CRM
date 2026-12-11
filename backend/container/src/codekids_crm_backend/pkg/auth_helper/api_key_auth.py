import hmac
from functools import cache
from pathlib import Path

from fastapi import HTTPException, status

API_KEY_FILE = Path("/run/secrets/api_key.txt")


@cache
def load_api_key() -> str | None:
    try:
        key = API_KEY_FILE.read_text().strip()
    except OSError:
        return None
    return key or None


def check_api_key(key: str) -> bool:
    expected = load_api_key()
    if not expected or not key:
        return False
    # constant-time compare so response timing does not leak the key
    return hmac.compare_digest(key.encode("utf-8"), expected.encode("utf-8"))

def api_key_gate(key: str)->None:
    if not check_api_key(key):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="invalid or missing API key",
        )