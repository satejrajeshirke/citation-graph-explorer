import unittest
from citation_graph import CitationGraph


class TestCitationGraph(unittest.TestCase):
    def test_most_cited(self):
        g = CitationGraph()
        g.add_citation("P2", "P1")
        g.add_citation("P3", "P1")
        self.assertEqual(g.most_cited(1), [("P1", 2)])


if __name__ == "__main__":
    unittest.main()
