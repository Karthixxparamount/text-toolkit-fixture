"""A few small text utility functions."""


def word_count(text: str) -> int:
    """Count whitespace-separated words in `text`."""
    return len(text.split())


def is_palindrome(text: str) -> bool:
    """Whether `text` reads the same forwards and backwards.

    Ignores case and any character that is not a letter or digit, so
    phrases like "A man, a plan, a canal: Panama" count as palindromes,
    not just single lowercase words.
    """
    normalized = "".join(char.lower() for char in text if char.isalnum())
    return normalized == normalized[::-1]


def unique_words(text: str) -> list[str]:
    """The distinct words in `text`, in first-seen order."""
    seen: list[str] = []
    for word in text.split():
        if word not in seen:
            seen.append(word)
    return seen
