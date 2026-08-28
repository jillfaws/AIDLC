"""Small text statistics helpers."""
from collections import Counter
from string import punctuation


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in *text*."""
    return len(text.split())


def char_count(text: str, include_spaces: bool = True) -> int:
    """Return the number of characters in *text*."""
    if include_spaces:
        return len(text)
    return len("".join(text.split()))


def top_words(text: str, n: int = 3) -> list[tuple[str, int]]:
    """Return the *n* most frequent words in *text* as ``(word, count)`` tuples.

    Words are whitespace-separated, compared case-insensitively, and have their
    leading and trailing punctuation stripped. Results are ordered
    most-frequent first; words sharing a count keep the order in which they
    first appear in *text*. Fewer than *n* tuples are returned when *text* has
    fewer distinct words.
    """
    words = (word.strip(punctuation) for word in text.lower().split())
    return Counter(word for word in words if word).most_common(n)
