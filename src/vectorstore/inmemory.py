from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List

from src.ingestion.pipeline import IngestChunk


@dataclass
class UpsertResult:
    inserted: int
    updated: int
    total: int


class InMemoryVectorStore:
    """A placeholder vector store.

    Day2 goal is to validate idempotent upsert mechanics and have a stable
    integration-test target without external dependencies.
    """

    def __init__(self) -> None:
        self._chunks: Dict[str, IngestChunk] = {}

    def upsert(self, chunks: Iterable[IngestChunk]) -> UpsertResult:
        inserted = 0
        updated = 0
        for c in chunks:
            if c.chunk_id in self._chunks:
                updated += 1
            else:
                inserted += 1
            self._chunks[c.chunk_id] = c
        return UpsertResult(inserted=inserted, updated=updated, total=len(self._chunks))

    def count(self) -> int:
        return len(self._chunks)

    def list_doc_ids(self) -> List[str]:
        return sorted({c.doc_id for c in self._chunks.values()})

    def query(self, query_text: str, *, top_k: int = 5) -> List[IngestChunk]:
        # naive keyword scoring as a deterministic stand-in
        q = (query_text or "").lower().strip()
        if not q:
            return []

        scored = []
        for c in self._chunks.values():
            t = c.text.lower()
            score = t.count(q)
            if score:
                scored.append((score, c))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [c for _, c in scored[:top_k]]
