"""textkit — tiny text helpers (Daily Build Loop sandbox for live acceptance checks)."""
import re


def slugify(s):
    """'Hello, World!' -> 'hello-world'"""
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def truncate_words(s, n):
    """'the quick brown fox', 2 -> 'the quick…'"""
    if n <= 0:
        raise ValueError("n must be positive")
    words = s.split()
    if len(words) <= n:
        return s
    return " ".join(words[:n]) + "…"
