from __future__ import annotations

from pathlib import Path

from src.ingestion.pipeline import build_doc_id, ingest_pdf
from src.vectorstore.inmemory import InMemoryVectorStore


def _run_ingest_and_idempotency(pdf: Path, query: str) -> None:
    assert pdf.exists()

    chunks = ingest_pdf(pdf, chunk_size=200, chunk_overlap=50)
    assert len(chunks) > 0

    doc_id = build_doc_id(pdf)
    assert all(c.doc_id == doc_id for c in chunks)
    assert all(c.source_path.endswith(pdf.name) for c in chunks)

    store = InMemoryVectorStore()
    res1 = store.upsert(chunks)
    assert res1.inserted == len(chunks)
    assert res1.updated == 0
    assert res1.total == len(chunks)

    res2 = store.upsert(chunks)
    assert res2.inserted == 0
    assert res2.updated == len(chunks)
    assert res2.total == len(chunks)

    hits = store.query(query, top_k=3)
    assert len(hits) >= 1


def test_ingestion_simple_pdf_to_chunks_and_idempotent_upsert() -> None:
    _run_ingest_and_idempotency(
        Path("tests/fixtures/sample_documents/simple.pdf"),
        query="Hello",
    )


def test_ingestion_with_images_pdf_to_chunks_and_idempotent_upsert() -> None:
    # Text extraction may still yield text, even when the PDF includes graphics.
    _run_ingest_and_idempotency(
        Path("tests/fixtures/sample_documents/with_images.pdf"),
        query="Ingestion",
    )
