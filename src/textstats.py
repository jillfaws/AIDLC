"""Small text statistics helpers."""
import string


def word_count(text: str | None) -> int:
    """Return the number of whitespace-separated words in *text*.

    Tokens made up entirely of punctuation are not counted, so
    ``"hello , world"`` has two words. An empty or whitespace-only
    string has none, and ``None`` has none rather than raising.
    """
    if text is None:
        return 0
    return sum(1 for token in text.split() if token.strip(string.punctuation))


def char_count(text: str, include_spaces: bool = True) -> int:
    """Return the number of characters in *text*."""
    if include_spaces:
        return len(text)
    return len("".join(text.split()))
