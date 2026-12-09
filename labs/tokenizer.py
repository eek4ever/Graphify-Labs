import re

_WORD = re.compile(r"[a-zA-Z']+")


def tokenize(text: str) -> list[str]:
    """Split text into lowercase words."""
    return [w.lower() for w in _WORD.findall(text)]
