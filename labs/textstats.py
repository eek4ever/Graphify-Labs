from collections import Counter

from .tokenizer import tokenize


def word_count(text: str) -> int:
    return len(tokenize(text))


def top_words(text: str, n: int = 5) -> list[tuple[str, int]]:
    return Counter(tokenize(text)).most_common(n)


def summarize(text: str, n: int = 3) -> dict:
    return {"words": word_count(text), "top": top_words(text, n)}
