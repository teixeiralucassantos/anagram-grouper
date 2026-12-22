"""Groups words into anagram sets, built from scratch: two words
are anagrams if one is a rearrangement of the other's letters
(case-insensitively), which is exactly captured by comparing their
letters sorted into a canonical order - two words are anagrams if
and only if their sorted-letter forms are identical."""

from __future__ import annotations

from collections import OrderedDict

__all__ = ["is_anagram", "group_anagrams", "anagram_signature"]


def anagram_signature(word: str) -> str:
    """A canonical form shared by every anagram of `word`: its
    letters, lowercased and sorted - any two words with the same
    signature are anagrams of each other, and any two anagrams
    always share the same signature."""
    return "".join(sorted(word.lower()))


def is_anagram(word_a: str, word_b: str) -> bool:
    return anagram_signature(word_a) == anagram_signature(word_b)


def group_anagrams(words: list[str]) -> list[list[str]]:
    """Groups `words` into lists of mutual anagrams. Groups are
    returned in the order their first member first appeared in
    `words`, and words within a group keep their relative input
    order - an `OrderedDict` keyed by signature makes both of these
    properties fall out naturally, rather than needing a separate
    sort or bookkeeping pass afterward."""
    groups: OrderedDict[str, list[str]] = OrderedDict()
    for word in words:
        signature = anagram_signature(word)
        groups.setdefault(signature, []).append(word)
    return list(groups.values())
