"""Graphify Labs: a small starter project."""
from .textstats import word_count, top_words, summarize
from .cli import main

__all__ = ["word_count", "top_words", "summarize", "main"]
