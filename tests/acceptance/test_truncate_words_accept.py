"""Acceptance tests for issue #4: truncate_words(s, n) keeps the first n words."""
import unittest

import textkit

ELLIPSIS = "…"


class TruncateWordsDropsWords(unittest.TestCase):
    """More than n words: keep the first n and append U+2026."""

    def test_issue_example(self):
        self.assertEqual(
            textkit.truncate_words("the quick brown fox", 2),
            "the quick" + ELLIPSIS,
        )

    def test_keep_only_first_word(self):
        self.assertEqual(
            textkit.truncate_words("the quick brown fox", 1),
            "the" + ELLIPSIS,
        )

    def test_drop_exactly_one_word_of_other_text(self):
        self.assertEqual(
            textkit.truncate_words("alpha bravo charlie delta echo", 4),
            "alpha bravo charlie delta" + ELLIPSIS,
        )

    def test_long_words_are_not_cut(self):
        self.assertEqual(
            textkit.truncate_words("extraordinarily complicated circumstances arose", 2),
            "extraordinarily complicated" + ELLIPSIS,
        )


class TruncateWordsKeepsShortText(unittest.TestCase):
    """No words dropped: return the text unchanged, without an ellipsis."""

    def test_issue_example(self):
        self.assertEqual(textkit.truncate_words("one two", 5), "one two")

    def test_exactly_n_words(self):
        self.assertEqual(textkit.truncate_words("one two", 2), "one two")

    def test_single_other_word_with_large_budget(self):
        self.assertEqual(textkit.truncate_words("pineapple", 100), "pineapple")

    def test_empty_text(self):
        self.assertEqual(textkit.truncate_words("", 3), "")

    def test_original_spacing_is_unchanged(self):
        text = "  red   green\nblue  "
        self.assertEqual(textkit.truncate_words(text, 3), text)


class TruncateWordsRejectsNonPositiveBudget(unittest.TestCase):
    """n <= 0 raises ValueError for any text."""

    def test_zero(self):
        with self.assertRaises(ValueError):
            textkit.truncate_words("the quick brown fox", 0)

    def test_negative_one(self):
        with self.assertRaises(ValueError):
            textkit.truncate_words("one two", -1)

    def test_large_negative_with_other_text(self):
        with self.assertRaises(ValueError):
            textkit.truncate_words("lorem ipsum dolor", -42)

    def test_empty_text(self):
        with self.assertRaises(ValueError):
            textkit.truncate_words("", 0)


if __name__ == "__main__":
    unittest.main()
