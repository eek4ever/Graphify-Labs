from labs.textstats import word_count, top_words, summarize
from labs.tokenizer import tokenize


def test_tokenize():
    assert tokenize("Hello, World!") == ["hello", "world"]


def test_word_count():
    assert word_count("a b c") == 3


def test_top_words():
    assert top_words("a a b", 1) == [("a", 2)]


def test_summarize():
    assert summarize("x y x", 1) == {"words": 3, "top": [("x", 2)]}
