# AI 行业研报决策支持工作台

一个面向 AI 产品/商业分析场景的本地 AI 文档分析工具。用户上传行业研报 PDF 后，系统可以生成结构化摘要、关键术语解释、产品洞察、基于研报片段的问答，并支持用户反馈记录和 Markdown 分析报告导出。

这个项目不是通用聊天机器人，而是围绕“从长研报中提炼产品判断”的真实任务设计，重点展示 AI 产品场景中的需求分析、MVP 定义、Prompt 迭代、RAG 流程、评估指标和产品复盘能力。

## 功能特性

- PDF 研报解析：提取可复制文本 PDF 的正文内容。
- 本地 RAG 检索：使用 `sentence-transformers` 构建本地向量索引。
- 结构化摘要：输出报告主题、核心结论、关键证据、机会点、风险和产品经理关注点。
- 术语解释：识别关键术语/指标，并解释其产品和商业分析价值。
- 产品洞察：生成产品机会排序、推荐 MVP、P0/P1/P2 功能、指标和风险。
- 文档问答：基于检索片段回答用户问题，并展示来源片段。
- 用户反馈：记录“有用/没用”和反馈备注，用于 Prompt 迭代。
- Markdown 导出：导出摘要、术语、洞察、问答、反馈和使用日志。

## 技术栈

- Python
- Streamlit
- PyMuPDF
- sentence-transformers
- numpy
- pandas
- Ollama
- qwen2.5:3b-instruct

## 项目结构

```text
.
├── app.py
├── requirements.txt
├── src/
│   ├── analytics.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── llm.py
│   ├── pdf_loader.py
│   └── prompts.py
└── docs/
    ├── PRD.md
    ├── portfolio.md
    ├── prompt-design.md
    ├── hai-ai-index-report-2025-analysis.md
    ├── test1-report-hai-ai-index-2025.md
    ├── test2-report-hai-ai-index-2025.md
    ├── test3-report-hai-ai-index-2025.md
    ├── three-round-test-summary.md
    └── user_testing.md
```

## 本地运行

### 1. 安装 Ollama 并拉取模型

建议先使用 3B 模型，适合 8GB 显存环境：

```powershell
ollama pull qwen2.5:3b-instruct
```

如果本机性能允许，也可以尝试 7B 模型：

```powershell
ollama pull qwen2.5:7b-instruct
```

### 2. 创建虚拟环境并安装依赖

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. 启动应用

```powershell
streamlit run app.py
```

默认访问地址：

```text
http://localhost:8501
```

## 使用流程

1. 上传一份可复制文本的行业研报 PDF。
2. 点击“解析研报”，构建本地检索索引。
3. 生成结构化摘要、术语解释和产品洞察。
4. 在问答框中围绕研报继续追问。
5. 对输出点击“有用/没用”，记录反馈备注。
6. 点击“下载 Markdown 报告”，导出当前分析结果。

## Prompt 迭代

项目基于 `HAI AI Index Report 2025` 完成三轮测试：

- V0.1：跑通 PDF 解析、摘要、术语、洞察和问答链路。
- V0.2：加入用户反馈机制，Prompt 区分报告事实和产品推断。
- V0.3：加入作品集友好约束，避免将高监管场景作为个人 MVP，推动产品洞察回到轻量、低监管、可验证方向。

详细复盘见：

- [三轮测试对比总结](docs/three-round-test-summary.md)
- [PRD](docs/PRD.md)
- [作品集说明](docs/portfolio.md)
- [样本报告分析沉淀](docs/hai-ai-index-report-2025-analysis.md)

## 当前限制

- 扫描版 PDF 需要先 OCR。
- 当前版本为本地 MVP，未包含账号、云端部署和数据库。
- 本地小模型输出质量会受模型规模、上下文长度和 PDF 解析质量影响。
- 检索实现为轻量版，后续可替换为 FAISS 或 Chroma。

## 后续计划

- 支持多份研报对比。
- 增加引用片段高亮。
- 支持反馈数据导出。
- 增加报告类型模板。
- 增加更细粒度的 Prompt 版本管理。
