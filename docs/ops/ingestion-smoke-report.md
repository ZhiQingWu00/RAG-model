# Ingestion Smoke Report (Day 2)

项目：/mnt/d/wu/AI

## 1. 目标
- 跑 PDF 摄取全流程（PDF -> Text -> Chunk）
- 验证 upsert 幂等（重复 upsert 不改变总量、只产生 updated）
- 提供可复制的验证命令与输出截图/日志（文本形式）

## 2. 输入样本
- tests/fixtures/sample_documents/simple.pdf
  - 内容："Day2 Ingestion Smoke PDF - Hello RAG Agent"
  - 说明：该 PDF 为仓库内 fixture（最小可用，便于持续回归）

- tests/fixtures/sample_documents/with_images.pdf
  - 内容："Day2 Ingestion Smoke PDF (with images)"
  - 说明：包含简单图形（用作“含图PDF”回归样本；当前 pipeline 仅验证文本抽取+chunk+幂等 upsert）

## 3. 验证命令
1) 运行集成测试：
- source .venv/bin/activate
- python -m pytest -q tests/integration/test_ingestion_pipeline.py

2) 运行 CLI 冒烟：
- source .venv/bin/activate
- python scripts/ingest.py --path tests/fixtures/sample_documents/simple.pdf --query Hello
- python scripts/ingest.py --path tests/fixtures/sample_documents/with_images.pdf --query Ingestion

## 4. 预期结果（验收口径）
- pytest 通过
- CLI 输出包含：
  - chunks>0
  - upsert#1 inserted=chunks updated=0
  - upsert#2 inserted=0 updated=chunks
  - query 命中至少 1 条
