"""Build and query academic paper citation graphs."""

from __future__ import annotations

from collections import defaultdict
from typing import Dict, List, Set


class CitationGraph:
    def __init__(self) -> None:
        self.cites: Dict[str, Set[str]] = defaultdict(set)
        self.cited_by: Dict[str, Set[str]] = defaultdict(set)

    def add_citation(self, paper: str, cited_paper: str) -> None:
        self.cites[paper].add(cited_paper)
        self.cited_by[cited_paper].add(paper)

    def most_cited(self, top_k: int = 3) -> List[tuple[str, int]]:
        ranked = sorted(((p, len(refs)) for p, refs in self.cited_by.items()), key=lambda x: x[1], reverse=True)
        return ranked[:top_k]
