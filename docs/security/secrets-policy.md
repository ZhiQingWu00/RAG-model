# Secrets Policy (Day 1 Deliverable)

适用范围：/mnt/d/wu/AI 项目内全部代码、配置、脚本、文档。

## 1. 硬性规则
1) 禁止将任何真实密钥写入以下位置：
- `config/*.yaml`
- `*.md` 文档
- `scripts/*`
- 测试 fixture

2) 真实密钥只允许在：
- 本地 `.env`（不提交）
- CI/CD Secret 管理器（后续接入）

3) 模板文件只保留占位符：
- `${LLM_API_KEY}` / `${EMBEDDING_API_KEY}` / `${VISION_API_KEY}`

## 2. 文件约定
- `config/settings.example.yaml`：可提交，必须是占位符。
- `.env.example`：可提交，必须为空值。
- `.env`：本地使用，不可提交。

## 3. 提交前检查
提交前执行：
- `grep -RIn "sk-" /mnt/d/wu/AI --exclude-dir=.git || true`
- `grep -RIn "api_key:" /mnt/d/wu/AI/config --exclude='*.example.yaml' || true`

若出现真实 key，必须先替换为占位符并轮换密钥。

## 4. 泄漏应急处理
1) 立即删除泄漏内容并覆盖历史（如需）。
2) 立即在供应商后台轮换密钥。
3) 回溯 24h 内调用日志，确认是否异常调用。
4) 在 `docs/reports/` 记录一次 incident（时间线+影响+处置）。

## 5. Day 1 验收口径
- 配置模板已就位。
- 项目目录无明文真实密钥。
- 团队成员知道“模板可提交、真实值不可提交”。
