"""Tests for textstats."""
from src.textstats import char_count, word_count


def test_word_count():
    assert word_count("hello world") == 2
    assert word_count("") == 0


def test_word_count_sentence():
    assert word_count("The quick brown fox jumps over the lazy dog.") == 9
    assert word_count("Hi, there! How are you?") == 5


def test_word_count_empty():
    assert word_count("") == 0
    assert word_count("   ") == 0
    assert word_count("\t\n ") == 0


def test_word_count_none():
    assert word_count(None) == 0


def test_word_count_extra_whitespace():
    assert word_count("  hello   world  ") == 2
    assert word_count("hello\tworld\nagain") == 3


def test_word_count_punctuation_only_tokens():
    assert word_count("hello , world") == 2
    assert word_count("hello -- world") == 2
    assert word_count("... !!! ???") == 0
    assert word_count("don't stop") == 2


def test_char_count():
    assert char_count("ab c") == 4
    assert char_count("ab c", include_spaces=False) == 3
