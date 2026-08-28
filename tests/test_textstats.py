"""Tests for textstats."""
from src.textstats import char_count, word_count


def test_word_count():
    assert word_count("hello world") == 2
    assert word_count("") == 0


def test_char_count():
    assert char_count("ab c") == 4
    assert char_count("ab c", include_spaces=False) == 3
