from __future__ import annotations
from functools import cache
from pathlib import Path


@cache
def load_secret(path: Path) -> str:
    try:
        key = path.read_text().strip()
    except OSError:
        raise SecretNotFound(str(path))
    return key


class SecretNotFound(RuntimeError):
    path: str
    
    def __init__(self, path: str):
        self.path = path
        
    def __str__(self):
        return f"Missing: {self.path}"
        