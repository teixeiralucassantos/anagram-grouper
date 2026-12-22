# anagram-grouper

Groups words into anagram sets, built entirely from scratch: two
words are anagrams if one is a rearrangement of the other's letters
(case-insensitively), captured by comparing their letters sorted
into a canonical form - two words are anagrams if and only if their
sorted-letter signatures are identical.

## Decisions worth knowing

- **The canonical "signature" of a word is its letters, lowercased
  and sorted.** This single property is both necessary and
  sufficient for two words to be anagrams: any rearrangement of the
  same multiset of letters sorts to the exact same string, and
  conversely two words that sort to the same string must be
  rearrangements of each other. This is what reduces anagram
  detection to a simple string-equality check.
- **`group_anagrams` uses an `OrderedDict` keyed by signature**,
  which makes two useful properties fall out naturally rather than
  needing a separate sort or bookkeeping pass afterward: groups are
  returned in the order their first member first appeared in the
  input, and words within each group keep their original relative
  order.
- **Correctness is verified pairwise, not just by matching a single
  expected grouping.** For many random shufflings of a known word
  set, every pair of words placed in the same group is checked to
  genuinely be anagrams of each other, and every pair across
  different groups is checked to not be - this is a stronger,
  order-independent correctness property than only comparing
  against one specific expected output.

## Usage

```python
from anagram_grouper import group_anagrams, is_anagram

group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
# [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]

is_anagram("listen", "silent")  # True
```

## Tests

`pytest` (14 tests) plus an end-to-end demo: grouping a word-game-
style word list into anagram families, confirming case-insensitive
matching, verifying the within-group/cross-group correctness
invariant directly, and 100 random shufflings of a known word set
all producing internally consistent groups.

- `test_every_pair_within_a_group_is_a_true_anagram_and_cross_group_pairs_are_not`
  and the demo's equivalent check are the strongest correctness
  checks here - an order-independent property that holds regardless
  of how the input happens to be shuffled, rather than comparing
  against one specific expected grouping.

## Known limitations

- Matching is purely letter-based; it does not account for spaces,
  punctuation, or treating multi-word phrases as a single anagram
  unit (e.g. "dormitory" vs "dirty room" would need the spaces
  stripped by the caller first, as this project does not do that
  normalization itself).
- Grouping is O(n * m log m) where m is the longest word's length
  (sorting each word's letters), which is efficient for realistic
  word-list sizes but is not the theoretically fastest possible
  approach (a character-count-based signature would avoid the
  sorting step, at the cost of more code for a modest gain).
