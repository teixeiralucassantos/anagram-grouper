"""Groups words into anagram sets, built from scratch."""

from .grouper import anagram_signature, group_anagrams, is_anagram

__version__ = "0.1.0"

__all__ = ["is_anagram", "group_anagrams", "anagram_signature"]
