import random

from anagram_grouper import anagram_signature, group_anagrams, is_anagram


class TestAnagramSignature:
    def test_anagrams_share_the_same_signature(self):
        assert anagram_signature("listen") == anagram_signature("silent")

    def test_the_signature_is_case_insensitive(self):
        assert anagram_signature("Listen") == anagram_signature("silent")

    def test_non_anagrams_have_different_signatures(self):
        assert anagram_signature("hello") != anagram_signature("world")


class TestIsAnagram:
    def test_a_true_anagram_pair(self):
        assert is_anagram("listen", "silent")

    def test_case_insensitivity(self):
        assert is_anagram("Dormitory", "dirty room".replace(" ", ""))

    def test_a_non_anagram_pair(self):
        assert not is_anagram("hello", "world")

    def test_a_word_is_an_anagram_of_itself(self):
        assert is_anagram("anything", "anything")

    def test_words_of_different_lengths_are_never_anagrams(self):
        assert not is_anagram("short", "muchlonger")


class TestGroupAnagrams:
    def test_the_classic_example_groups_correctly(self):
        words = ["eat", "tea", "tan", "ate", "nat", "bat"]
        assert group_anagrams(words) == [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

    def test_an_empty_list_groups_to_an_empty_list(self):
        assert group_anagrams([]) == []

    def test_a_single_word_forms_its_own_group(self):
        assert group_anagrams(["solo"]) == [["solo"]]

    def test_every_word_appears_in_exactly_one_group(self):
        words = ["eat", "tea", "tan", "ate", "nat", "bat", "cat"]
        groups = group_anagrams(words)
        all_grouped_words = [word for group in groups for word in group]
        assert sorted(all_grouped_words) == sorted(words)

    def test_groups_preserve_each_words_relative_input_order(self):
        words = ["bca", "abc", "cab", "xyz"]
        groups = group_anagrams(words)
        anagram_group = next(g for g in groups if "abc" in g)
        assert anagram_group == ["bca", "abc", "cab"]


class TestRandomStressGroupingConsistency:
    def test_every_pair_within_a_group_is_a_true_anagram_and_cross_group_pairs_are_not(self):
        """The core correctness property for anagram grouping: no
        matter how words are shuffled, every pair of words placed
        in the same group must be genuine anagrams of each other,
        and no two words in different groups may be anagrams -
        checked exhaustively across all pairs for many random word
        lists, not just a single hand-picked example."""
        rng = random.Random(1)
        base_words = ["eat", "tea", "ate", "tan", "nat", "bat", "cat", "act", "tac", "dog", "god"]
        for _ in range(100):
            shuffled = list(base_words)
            rng.shuffle(shuffled)
            groups = group_anagrams(shuffled)

            for group in groups:
                for i in range(len(group)):
                    for j in range(i + 1, len(group)):
                        assert is_anagram(group[i], group[j])

            for gi in range(len(groups)):
                for gj in range(gi + 1, len(groups)):
                    assert not is_anagram(groups[gi][0], groups[gj][0])
