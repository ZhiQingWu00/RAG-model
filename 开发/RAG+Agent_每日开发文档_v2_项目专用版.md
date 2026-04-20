# RAG + Agent 项目每日开发文档 v2（项目专用版）

适配项目：/mnt/d/wu/MODULAR-RAG
生成时间：2026-04-20
定位：基于你当前真实代码仓库、真实目录结构、真实模型/向量库配置，给出的“可直接执行”的每日开发文档。

==================================================
一、项目现状（从仓库实际信息提取）
==================================================

1) 当前技术栈（已落地）
- 语言：Python >=3.10
- 包管理：pyproject.toml（hatchling）
- RAG 核心库：
  - chromadb
  - langchain-text-splitters
  - jieba
  - markitdown[pdf]
- 协议层：mcp
- 可观测与管理：streamlit
- 评估：ragas + datasets
- 测试：pytest + pytest-asyncio + pytest-mock + pytest-cov

2) 当前模型与向量配置（config/settings.yaml）
- LLM provider: deepseek
- LLM model: deepseek-chat
- Embedding provider: qwen（DashScope compatible-mode）
- Embedding model: text-embedding-v3（dimensions=1024）
- Vision LLM provider: qwen
- Vision model: qwen-vl-max
- Vector Store: chroma（persist_directory=./data/db/chroma, collection=knowledge_hub）
- 检索：dense_top_k=20, sparse_top_k=20, fusion_top_k=10, rrf_k=60
- Rerank：enabled=true, provider=llm, top_k=5

3) 当前目录（核心）
- src/ingestion/*                   数据摄取链路
- src/core/query_engine/*           混合检索与重排
- src/libs/*                        各类可插拔工厂与实现
- src/mcp_server/*                  MCP 协议服务与工具
- src/observability/*               日志、追踪、dashboard
- tests/unit|integration|e2e/*      三层测试
- scripts/ingest.py                 文档摄取CLI
- scripts/query.py                  查询CLI
- scripts/evaluate.py               评估CLI
- src/observability/dashboard/app.py Streamlit入口

4) 当前“Agent化”状态判断
- 你这套是“强 RAG + MCP Tool 服务化”架构。
- 已具备被 Copilot/Claude 等 Agent 调用能力（MCP tools）。
- 若要成为“完整 Agent 系统”，下一步是增加：
  - 任务规划层（Planner）
  - 多工具编排与状态机
  - 安全执行策略（工具ACL + 审批）

==================================================
二、v2 开发目标（相对 v1 的升级）
==================================================

目标从“通用落地”升级为“项目专用冲刺”：
- 不再写泛化目录，全部用 /mnt/d/wu/MODULAR-RAG 真实路径
- 每天给出可执行命令
- 每天绑定对应模块与验收标准
- 明确“RAG -> Agent 化”的增量路线

建议周期：15 个工作日（当前仓库已具备大量基础能力）

==================================================
三、每日开发计划（v2 专用）
==================================================

Day 1：环境基线与配置安全化
目标：统一本地运行，去除明文密钥风险。
执行：
- 校验依赖安装与基础脚本可运行。
- 将 config/settings.yaml 中 key 改为环境变量注入（保留模板，不存真实key）。
产出物：
- /mnt/d/wu/MODULAR-RAG/config/settings.example.yaml
- /mnt/d/wu/MODULAR-RAG/.env.example
- /mnt/d/wu/MODULAR-RAG/docs/security/secrets-policy.md
命令：
- cd /mnt/d/wu/MODULAR-RAG
- pytest -q tests/unit/test_config_loading.py
验收：
- 无真实密钥入库；配置加载测试通过。

Day 2：摄取链路回归（PDF->Chunk->Embedding->Upsert）
目标：验证 ingestion 全链路稳定。
执行：
- 用 fixtures 的 PDF 跑摄取。
- 检查 chunk 数、image 数、trace 写入。
产出物：
- logs/traces.jsonl（新增记录）
- docs/ops/ingestion-smoke-report.md
命令：
- python scripts/ingest.py --path tests/fixtures/sample_documents/simple.pdf --collection default --verbose
- pytest -q tests/integration/test_ingestion_pipeline.py
验收：
- 摄取成功，且可查询到入库文档片段。

Day 3：Hybrid Search 质量基线
目标：固定 dense+sparse+RRF 基准分数。
执行：
- 跑 query 脚本，采集 dense/sparse/fusion 对比。
- 记录 Hit@K / MRR 基线。
产出物：
- docs/eval/hybrid-baseline-day3.md
命令：
- python scripts/query.py --query "RRF 是什么" --collection default --verbose
- pytest -q tests/integration/test_hybrid_search.py
验收：
- 输出可复现基线表格（至少10条问题）。

Day 4：Rerank 策略校准（LLM rerank）
目标：验证重排收益与成本。
执行：
- 对比 no-rerank 与 rerank=true 结果。
- 调整 rerank.top_k 与候选池大小。
产出物：
- docs/eval/rerank-ablation-day4.md
命令：
- python scripts/query.py --query "Azure OpenAI 配置步骤" --collection default --verbose --no-rerank
- python scripts/query.py --query "Azure OpenAI 配置步骤" --collection default --verbose
- pytest -q tests/unit/test_reranker_fallback.py tests/unit/test_llm_reranker.py
验收：
- 准确率提升可量化，且失败可回退。

Day 5：多模态（Image Captioning）稳定性
目标：验证图像描述对检索的增益。
执行：
- 使用含图PDF摄取。
- 查询图像相关问题并验证命中。
产出物：
- docs/eval/multimodal-retrieval-day5.md
命令：
- python scripts/ingest.py --path tests/fixtures/sample_documents/with_images.pdf --collection default --verbose
- pytest -q tests/integration/test_vision_llm_integration.py
验收：
- “搜文字出图”路径可复现。

Day 6：MCP Tool 可用性回归
目标：确保对外 tool 接口稳定。
执行：
- 回归 query_knowledge_hub / list_collections / get_document_summary。
- 校验结构化返回与引用字段。
产出物：
- docs/mcp/tool-contract-checklist.md
命令：
- pytest -q tests/unit/test_protocol_handler.py tests/unit/test_list_collections.py tests/unit/test_get_document_summary.py
- pytest -q tests/integration/test_mcp_server.py
验收：
- 工具协议字段完整，错误码行为一致。

Day 7：可观测性增强（Trace可读性）
目标：让坏case可定位。
执行：
- 增强 trace 字段：query_id、stage_latency、fallback_reason、provider。
- 回归 dashboard trace 页面。
产出物：
- src/core/trace/*（必要增强）
- docs/ops/trace-schema-v2.md
命令：
- pytest -q tests/unit/test_trace_context.py tests/unit/test_trace_service.py
- pytest -q tests/integration/test_query_trace.py tests/integration/test_ingestion_trace.py
验收：
- 任意一次失败可追到具体阶段。

Day 8：Dashboard 数据页与追踪页联调
目标：可视化管理闭环可用。
执行：
- 修正数据浏览、ingestion manager、query traces 交互。
- 验证空数据/坏数据容错。
产出物：
- docs/ops/dashboard-smoke-day8.md
命令：
- streamlit run src/observability/dashboard/app.py
- pytest -q tests/e2e/test_dashboard_smoke.py tests/unit/test_evaluation_panel.py
验收：
- 六页面可稳定打开，关键数据可展示。

Day 9：评估体系落地（Golden Set）
目标：建立持续回归评测。
执行：
- 固化 tests/fixtures/golden_test_set.json。
- 接入 scripts/evaluate.py 日常跑分。
产出物：
- docs/eval/golden-set-policy.md
- docs/eval/baseline-day9.md
命令：
- python scripts/evaluate.py --help
- pytest -q tests/unit/test_eval_runner.py tests/unit/test_ragas_evaluator.py
验收：
- 评估可一键运行，输出可对比历史。

Day 10：性能优化（索引与缓存）
目标：降低端到端查询时延。
执行：
- 优化 BM25 索引加载路径和向量查询参数。
- 增加常见 query 结果缓存策略（若已有则调参）。
产出物：
- docs/perf/query-latency-day10.md
命令：
- pytest -q tests/unit/test_bm25_indexer_roundtrip.py tests/unit/test_dense_retriever.py tests/unit/test_sparse_retriever.py
验收：
- P95 时延下降（给出前后对比）。

Day 11：文档生命周期管理强化
目标：删除/重摄取一致性。
执行：
- 强化 DocumentManager 的跨存储删除验证。
- 增补失败回滚与幂等测试。
产出物：
- docs/data/document-lifecycle-day11.md
命令：
- pytest -q tests/unit/test_document_manager.py tests/unit/test_vector_upserter_idempotency.py tests/unit/test_image_storage.py
验收：
- delete_document 后无脏索引残留。

Day 12：安全治理（工具权限与输入防护）
目标：避免高风险调用与注入。
执行：
- 为 MCP tools 引入权限标签（read/query/admin）。
- 增加输入过滤与参数白名单。
产出物：
- docs/security/mcp-tool-acl.md
- docs/security/input-guard.md
命令：
- pytest -q tests/unit/test_protocol_handler.py
验收：
- 非法参数与越权访问可拦截。

Day 13：RAG->Agent 增量设计（规划层）
目标：完成 Agent 化设计，不破坏现有RAG。
执行：
- 新增 docs/agent/agent-layer-design.md
- 定义 Planner、Tool Router、Execution State。
产出物：
- docs/agent/agent-layer-design.md
- docs/agent/tool-routing-policy.md
验收：
- 评审通过，可进入实现。

Day 14：Agent MVP 实现（单轮工具编排）
目标：在现有 MCP tools 基础上形成最小 Agent 回路。
执行：
- 实现 intent -> tool select -> execute -> response 1轮链路。
- 输出标准执行 trace。
产出物：
- src/agent/*（新增目录，按评审方案）
- tests/unit/test_agent_router.py（新增）
命令：
- pytest -q tests/unit
验收：
- 至少3类任务可正确选工具。

Day 15：发布候选与复盘
目标：产出 v2 RC（RAG + Agent MVP）。
执行：
- 全量测试、关键脚本冒烟、文档补齐。
- 产出 Roadmap v3。
产出物：
- docs/release/rc-v2-checklist.md
- docs/retrospective/v2-retro.md
- docs/roadmap/v3.md
命令：
- pytest -q
验收：
- RC checklist 全绿，可演示可复现。

==================================================
四、每日填写模板（项目专用）
==================================================

日期：
分支：
负责人：

今日目标（P0/P1/P2）：
1)
2)
3)

实际完成：
1)
2)
3)

涉及文件（真实路径）：
- /mnt/d/wu/MODULAR-RAG/

执行命令与结果：
- 命令：
- 输出摘要：
- 失败日志位置：

验收结论：
- 功能：通过/不通过
- 质量：通过/不通过
- 性能：通过/不通过
- 安全：通过/不通过

风险与阻塞：
-

明日计划：
1)
2)
3)

==================================================
五、你这个项目下一步最关键的3件事（建议）
==================================================

1) 先做配置安全化（Day1），避免 key 管理风险。
2) 先固定评测基线（Day3/Day9），让每次优化可量化。
3) 再做 Agent 增量（Day13/14），避免“先加复杂度后补质量”。

---
备注：本 v2 已按你当前仓库真实结构、模型供应商、向量库配置适配，可直接作为项目日报与冲刺计划使用。