# RAG + Agent 项目每日开发文档（v1）

项目来源：📘 RAG + Agent 全栈项目开发文档（纯开发逻辑版）
文档目标：将“开发逻辑版”落成可执行的“每日推进版”
建议周期：20个工作日（4周）

---

## 使用说明（每日填写）
每天下班前补齐以下字段：
1) 今日目标
2) 今日完成
3) 关键产出物（文件/接口/表结构/脚本）
4) 验收结果（通过/未通过 + 证据）
5) 风险与阻塞
6) 明日计划

统一状态标签：
- P0：必须完成
- P1：重要
- P2：优化项

---

## Day 1：项目基线与架构冻结
今日目标：冻结MVP范围，明确RAG层与Agent层边界。
今日完成：
- 确定系统主流程：用户输入 -> Agent路由 -> RAG/工具/直答 -> 结果整合。
- 输出模块边界：前端、后端API、RAG、Agent、工具层、模型层、向量库。
关键产出物：
- docs/architecture/system-overview.md
- docs/architecture/module-boundary.md
验收标准：
- 评审会通过（产品/研发/算法三方一致）。
风险与阻塞：
- 若业务场景不清晰，先锁定1个主场景（企业知识问答）。
明日计划：完成技术选型与工程脚手架。

## Day 2：技术选型与工程初始化
今日目标：完成后端/前端/存储/模型选型，建仓。
今日完成：
- 确认后端框架、前端框架、向量库方案、模型调用网关。
- 初始化仓库目录与基础CI（lint/test）。
关键产出物：
- README.md
- docs/tech-stack.md
- backend/, frontend/, scripts/, docs/
验收标准：
- 本地一键启动空服务成功。
风险与阻塞：
- 向量库部署复杂时，先用本地轻量版验证流程。
明日计划：数据接入与清洗流程。

## Day 3：数据接入与文档清洗
今日目标：完成原始文档导入和清洗规则。
今日完成：
- 支持md/txt/pdf基础抽取。
- 清洗策略：去噪、去重复、结构保留（标题层级）。
关键产出物：
- backend/rag/ingest/loaders/
- backend/rag/ingest/cleaning.py
- docs/rag/data-cleaning-rules.md
验收标准：
- 3类样本文档可稳定抽取为标准文本。
风险与阻塞：
- PDF解析质量波动，记录坏样本用于回归。
明日计划：Chunk切分策略实现。

## Day 4：Chunk切分（固定+语义）
今日目标：实现两种切分策略并可配置。
今日完成：
- 固定长度切分（chunk_size/overlap）。
- 语义切分（按标题/段落优先，句级兜底）。
关键产出物：
- backend/rag/chunking/fixed_chunker.py
- backend/rag/chunking/semantic_chunker.py
- docs/rag/chunking-strategy.md
验收标准：
- 抽样评估：chunk语义完整率达到预期阈值。
风险与阻塞：
- 切分太碎导致召回噪声，需调参。
明日计划：Embedding与向量入库。

## Day 5：Embedding与向量数据库入库
今日目标：实现文本向量化与索引写入。
今日完成：
- 接入Embedding模型。
- 建立向量索引与元数据结构（doc_id/chunk_id/source/section）。
关键产出物：
- backend/rag/embedding/embedder.py
- backend/rag/vectorstore/indexer.py
- docs/rag/vector-schema.md
验收标准：
- 1000+ chunk可成功入库，检索延迟可接受。
风险与阻塞：
- 向量维度或模型版本不一致需加校验。
明日计划：Retriever召回接口。

## Day 6：Retriever召回（Top-K）
今日目标：完成语义检索召回链路。
今日完成：
- 查询向量化。
- Top-K相似度召回接口。
关键产出物：
- backend/rag/retriever.py
- backend/api/routes/retrieve.py
验收标准：
- 给定测试问题可返回相关chunk列表（含分数）。
风险与阻塞：
- 召回多噪声，准备Rerank接入。
明日计划：Rerank精排。

## Day 7：Rerank精排与Context构建
今日目标：提高检索准确率并形成可投喂上下文。
今日完成：
- 接入Rerank模型（Query+Chunk评分）。
- Top-N拼接策略（长度预算、去重、连贯性）。
关键产出物：
- backend/rag/reranker.py
- backend/rag/context_builder.py
- docs/rag/context-policy.md
验收标准：
- 相比仅召回方案，命中率明显提升。
风险与阻塞：
- Rerank成本偏高，准备缓存策略。
明日计划：RAG问答端到端闭环。

## Day 8：RAG问答闭环（MVP）
今日目标：实现“问题->检索->生成->回答”完整流程。
今日完成：
- 完成RAG pipeline服务。
- 增加引用来源展示（source/doc_id）。
关键产出物：
- backend/rag/pipeline.py
- backend/api/routes/chat_rag.py
验收标准：
- 10个基准问题可稳定回答并附来源。
风险与阻塞：
- 幻觉仍存在，需加回答约束模板。
明日计划：Agent框架与工具协议。

## Day 9：Agent基础框架与工具协议
今日目标：搭建Agent决策主循环和Tool接口规范。
今日完成：
- 定义Tool schema（name/description/input/output/errors）。
- Agent支持“选择工具->执行->观察结果”。
关键产出物：
- backend/agent/core.py
- backend/agent/tool_schema.py
- docs/agent/tool-contract.md
验收标准：
- Agent可调1个Mock工具并返回执行结果。
风险与阻塞：
- 工具描述不清会误选，需补充few-shot。
明日计划：接入RAG工具与计算工具。

## Day 10：多工具接入（RAG/计算/API）
今日目标：完成常用工具集第一版。
今日完成：
- RAG工具接入。
- 计算工具接入。
- 外部API工具接入（示例：天气/汇率）。
关键产出物：
- backend/tools/rag_tool.py
- backend/tools/calculator_tool.py
- backend/tools/external_api_tool.py
验收标准：
- Agent在不同问题下可正确选工具。
风险与阻塞：
- 外部API限流，加入重试与降级。
明日计划：Agent路由策略与兜底。

## Day 11：Agent路由策略与兜底策略
今日目标：实现问题分类路由和失败兜底。
今日完成：
- 路由分流：知识问答/计算/实时数据/直答。
- 失败兜底：超时、空结果、工具异常。
关键产出物：
- backend/agent/router.py
- backend/agent/fallback.py
验收标准：
- 典型失败场景可回退，不崩溃。
风险与阻塞：
- 路由误判，加入规则+模型混合策略。
明日计划：多步推理与中间状态管理。

## Day 12：多步推理（ReAct风格）
今日目标：支持“思考-行动-观察”多轮。
今日完成：
- 最大步数限制与停止条件。
- 中间状态记录（trace_id、step日志）。
关键产出物：
- backend/agent/loop.py
- backend/agent/state.py
- docs/agent/multi-step-policy.md
验收标准：
- 复杂任务可在多步内完成且可追踪。
风险与阻塞：
- 步数过多导致延迟上涨，需加早停。
明日计划：后端统一API与会话管理。

## Day 13：后端统一API与会话管理
今日目标：把RAG与Agent流程统一到聊天API。
今日完成：
- /chat接口统一接入。
- 会话ID、上下文窗口、历史裁剪策略。
关键产出物：
- backend/api/routes/chat.py
- backend/service/session_manager.py
验收标准：
- 前端一次调用即可完成全链路问答。
风险与阻塞：
- 历史过长影响成本，启用摘要压缩。
明日计划：前端聊天页联调。

## Day 14：前端聊天页与结果展示
今日目标：完成可用的Web交互界面。
今日完成：
- 输入框、消息流、加载状态。
- 展示来源引用、工具调用结果摘要。
关键产出物：
- frontend/src/pages/chat.tsx
- frontend/src/components/MessageList.tsx
验收标准：
- 用户可连续对话并看到可解释结果。
风险与阻塞：
- 长消息渲染卡顿，加入虚拟列表。
明日计划：日志、监控、评测面板。

## Day 15：可观测性（日志/指标/追踪）
今日目标：建立问题定位与性能分析能力。
今日完成：
- 结构化日志（query, tool, latency, token）。
- 指标看板（成功率、P95时延、工具命中率）。
关键产出物：
- backend/observability/logger.py
- backend/observability/metrics.py
- docs/ops/observability.md
验收标准：
- 任一请求可通过trace_id追踪全链路。
风险与阻塞：
- 日志量过大，配置采样策略。
明日计划：RAG质量评测集建设。

## Day 16：评测集与离线评估
今日目标：构建RAG+Agent评测基线。
今日完成：
- 建立问答评测集（准确性、引用正确性）。
- Agent评测（工具选择准确率、任务完成率）。
关键产出物：
- eval/datasets/*.jsonl
- eval/run_eval.py
- docs/eval/baseline-report-day16.md
验收标准：
- 输出可复现的基线分数。
风险与阻塞：
- 标注标准不一致，先定义评分细则。
明日计划：性能优化（缓存与并发）。

## Day 17：性能优化（缓存/并发）
今日目标：降低时延和成本。
今日完成：
- 查询缓存、向量缓存。
- 并发检索与超时控制。
关键产出物：
- backend/cache/query_cache.py
- backend/cache/vector_cache.py
- backend/service/concurrency.py
验收标准：
- 平均响应时延下降，成本可见降低。
风险与阻塞：
- 缓存污染，加入TTL和版本键。
明日计划：安全与权限控制。

## Day 18：安全设计与权限治理
今日目标：降低工具误调用与注入风险。
今日完成：
- 输入过滤（prompt injection基础防护）。
- 工具权限分级（只读/写入/高危）。
- 高危工具二次确认机制。
关键产出物：
- backend/security/input_guard.py
- backend/security/tool_acl.py
- docs/security/policy.md
验收标准：
- 安全测试用例通过（越权/注入/非法参数）。
风险与阻塞：
- 防护过严影响可用性，灰度调优。
明日计划：端到端回归与发布准备。

## Day 19：全链路回归与发布候选
今日目标：产出可发布RC版本。
今日完成：
- 功能回归、性能回归、安全回归。
- 修复P0/P1缺陷并冻结版本。
关键产出物：
- docs/release/rc-checklist.md
- CHANGELOG.md
验收标准：
- 回归通过率达到发布门槛。
风险与阻塞：
- 遗留缺陷超预期，延后发布并降scope。
明日计划：上线演练与项目复盘。

## Day 20：上线演练与复盘
今日目标：完成上线与下一阶段路线图。
今日完成：
- 上线演练（回滚、告警、值班机制）。
- 项目复盘：效果、问题、优化路线。
关键产出物：
- docs/release/go-live-runbook.md
- docs/retrospective/week4-retro.md
- docs/roadmap/v2-plan.md
验收标准：
- 具备可持续迭代能力（监控+评测+流程）。
风险与阻塞：
- 线上数据分布与离线不一致，启动持续评测。
明日计划：进入V2（多模态、多Agent、权限系统）。

---

## 每日记录模板（复制即用）
日期：
负责人：

今日目标（P0/P1/P2）：
1)
2)
3)

今日完成：
1)
2)
3)

关键产出物：
- 文件/接口：
- 提交记录：
- 测试报告：

验收结果：
- 功能验收：
- 性能验收：
- 安全验收：

风险与阻塞：
- 

明日计划：
1)
2)
3)
