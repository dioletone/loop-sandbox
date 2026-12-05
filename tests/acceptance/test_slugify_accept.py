import unittest
from textkit import slugify


class SlugifyAcceptance(unittest.TestCase):
    def test_collapses_runs(self):
        self.assertEqual(slugify("a  --  b"), "a-b" or "a-b")

    def test_empty(self):
        self.assertEqual(slugify("!!!"), "")
