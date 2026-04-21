from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Allow running as `python scripts/ingest.py ...` without installing the package.
REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.ingestion.pipeline import ingest_pdf
from src.vectorstore.inmemory import InMemoryVectorStore


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Day2 ingestion smoke CLI")
    p.add_argument("--path", required=True, help="Path to a PDF file")
    p.add_argument("--chunk-size", type=int, default=800)
    p.add_argument("--chunk-overlap", type=int, default=120)
    p.add_argument("--query", default="", help="Optional query after ingest")
    p.add_argument("--top-k", type=int, default=3)
    return p


def main() -> int:
    args = build_parser().parse_args()
    pdf_path = Path(args.path)

    chunks = ingest_pdf(pdf_path, chunk_size=args.chunk_size, chunk_overlap=args.chunk_overlap)

    store = InMemoryVectorStore()
    res1 = store.upsert(chunks)
    res2 = store.upsert(chunks)  # idempotency check

    print(f"doc={pdf_path} chunks={len(chunks)}")
    print(f"upsert#1 inserted={res1.inserted} updated={res1.updated} total={res1.total}")
    print(f"upsert#2 inserted={res2.inserted} updated={res2.updated} total={res2.total}")

    if args.query:
        hits = store.query(args.query, top_k=args.top_k)
        print(f"query={args.query!r} hits={len(hits)}")
        for i, h in enumerate(hits, 1):
            preview = h.text.replace("\n", " ")
            if len(preview) > 120:
                preview = preview[:120] + "..."
            print(f"[{i}] {h.chunk_id} :: {preview}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
