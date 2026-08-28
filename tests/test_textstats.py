"""Tests for textstats."""
from src.textstats import char_count, top_words, word_count


def test_word_count():
    assert word_count("hello world") == 2
    assert word_count("") == 0


def test_char_count():
    assert char_count("ab c") == 4
    assert char_count("ab c", include_spaces=False) == 3


def test_top_words():
    assert top_words("a b a c a b") == [("a", 3), ("b", 2), ("c", 1)]


def test_top_words_is_case_insensitive():
    assert top_words("The the THE cat", n=1) == [("the", 3)]


def test_top_words_strips_punctuation():
    assert top_words("hi, hi! bye.", n=2) == [("hi", 2), ("bye", 1)]
    assert top_words("-- hi") == [("hi", 1)]


def test_top_words_respects_n():
    assert top_words("a a b b c c", n=2) == [("a", 2), ("b", 2)]
    assert top_words("a b c d") == [("a", 1), ("b", 1), ("c", 1)]
    assert top_words("a b c", n=0) == []


def test_top_words_ties_keep_first_appearance_order():
    assert top_words("cherry apple apple banana banana", n=2) == [
        ("apple", 2),
        ("banana", 2),
    ]


def test_top_words_handles_empty_and_short_input():
    assert top_words("") == []
    assert top_words("solo", n=5) == [("solo", 1)]
