from __future__ import annotations

import hashlib
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from pypdf import PdfReader


@dataclass(frozen=True)
class IngestChunk:
    """A minimal chunk representation for Day2 ingestion regression.

    We intentionally keep it small so it is easy to test and iterate.
    """

    doc_id: str
    chunk_id: str
    text: str
    source_path: str


def compute_file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def extract_pdf_text(path: Path) -> str:
    reader = PdfReader(str(path))
    parts: list[str] = []
    for page in reader.pages:
        txt = page.extract_text() or ""
        if txt.strip():
            parts.append(txt)
    return "\n".join(parts).strip()


def simple_chunk_text(text: str, *, chunk_size: int = 800, chunk_overlap: int = 120) -> list[str]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be > 0")
    if chunk_overlap < 0:
        raise ValueError("chunk_overlap must be >= 0")
    if chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be < chunk_size")

    s = (text or "").strip()
    if not s:
        return []

    chunks: list[str] = []
    i = 0
    step = chunk_size - chunk_overlap
    while i < len(s):
        chunk = s[i : i + chunk_size].strip()
        if chunk:
            chunks.append(chunk)
        i += step
    return chunks


def build_doc_id(path: Path) -> str:
    # Doc id should be stable across runs for idempotency checks.
    return f"sha256:{compute_file_sha256(path)}"


def ingest_pdf(
    path: Path,
    *,
    chunk_size: int = 800,
    chunk_overlap: int = 120,
) -> list[IngestChunk]:
    path = Path(path)
    text = extract_pdf_text(path)
    doc_id = build_doc_id(path)
    texts = simple_chunk_text(text, chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    out: list[IngestChunk] = []
    for idx, t in enumerate(texts):
        out.append(
            IngestChunk(
                doc_id=doc_id,
                chunk_id=f"{doc_id}::c{idx:05d}",
                text=t,
                source_path=str(path),
            )
        )
    return out
