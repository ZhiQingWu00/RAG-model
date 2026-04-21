# rag-agent-ai

Minimal runnable scaffold for a RAG + Agent project.

## Quickstart

```bash
cd /mnt/d/wu/AI
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

## Day2 (ingestion regression) smoke

```bash
source .venv/bin/activate
python scripts/ingest.py --path tests/fixtures/sample_documents/simple.pdf --query Hello
python scripts/ingest.py --path tests/fixtures/sample_documents/with_images.pdf --query Ingestion
python -m pytest -q tests/integration/test_ingestion_pipeline.py
```
