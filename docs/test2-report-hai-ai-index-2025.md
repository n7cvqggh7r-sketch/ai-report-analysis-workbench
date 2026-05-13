# 第二次测试复盘：HAI AI Index Report 2025

## 1. 测试背景

本次测试是在 V0.2 Prompt 迭代和反馈机制加入之后进行的。测试文档仍然使用 `HAI AI Index Report 2025`，目的是观察第一次复盘中发现的问题是否得到改善。

第一次测试的主要问题包括：

- 产品洞察发散，缺少聚焦的 MVP 方向。
- 问答在处理“最大/最重要”类问题时证据不足。
- 术语解释偏百科化。
- 没有区分报告事实和模型推断。

V0.2 主要改动包括：

- Prompt 增加 `report-backed facts` 和 `product inference` 区分。
- 产品洞察要求输出机会排序、推荐 MVP、P0/P1/P2、指标和风险。
- 问答要求在排序类问题中进行候选项比较。
- 页面增加“有用/没用 + 反馈备注”的反馈机制。

## 2. 测试目标

- 验证摘要是否更有证据意识。
- 验证术语解释是否更贴近产品/商业分析视角。
- 验证产品洞察是否更聚焦、更适合 MVP。
- 验证问答是否能更谨慎地处理具体问题。
- 验证反馈按钮是否能沉淀用户主观评价。

## 3. 测试结果概览

本次测试保存于 `docs/result2.md`。

用户反馈记录：

| 模块 | 反馈 |
| --- | --- |
| 结构化摘要 | 没用 |
| 术语解释 | 有用 |
| 产品洞察 | 有用 |

从反馈看，V0.2 的术语解释和产品洞察有明显改善，但摘要模块仍没有充分满足用户任务。

## 4. 模块复盘

### 4.1 结构化摘要

本次摘要已经能够区分：

- `Report-backed facts`
- `Interpretation or inference`

这是一个重要改进，说明模型开始把“报告原文支持的事实”和“基于事实的理解”分开表达。

有效输出：

- 能识别报告主题：AI 对社会、经济和全球治理的影响持续增强。
- 能提取新数据类型：AI hardware、inference costs、AI publication、patenting trends、responsible AI practices。
- 能抓住关键证据：MMMU、GPQA、SWE-bench、FDA AI 医疗设备、自动驾驶等。

不足：

- 用户反馈为“没用”，说明摘要虽然更规范，但还不够贴近用户的实际任务。
- 摘要仍偏“报告概述”，缺少“产品经理应该关注什么”的提炼。
- 没有输出优先级，例如哪些结论最适合继续转成产品机会。

下一步改进：

- 摘要模块增加“产品经理最应关注的 3 个结论”。
- 增加“可转化为产品机会的信号”和“需要谨慎使用的证据”。

### 4.2 术语解释

本次术语解释相比第一次明显更好。

有效输出：

- 术语更贴近产品和商业分析，例如：
  - Corporate Adoption of Responsible AI Practices
  - AI Performance on Benchmarks
  - AI as a Driver of Business Value
  - Trust and Transparency
  - Bias and Fairness Concerns
- 每个术语都包含解释、重要性、报告语境和类型。
- 用户反馈为“有用”，说明这个模块已经具备保留价值。

不足：

- 个别术语仍然较宽泛，例如 AI Index、AI Impact on Public Life。
- 可以继续增加“适合追问的问题”，帮助用户从术语进入分析。

下一步改进：

- 术语解释可以增加一列“产品追问方向”。

### 4.3 产品洞察

本次产品洞察的结构明显增强，已经包含：

- Product Opportunity Ranking
- Recommended MVP Direction
- Feature Design
- Key Product Metrics
- Required Model Capabilities
- Main Risks
- Project Retrospective Conclusion

有效输出：

- 能按目标用户、痛点、报告证据、MVP 可行性和风险拆解机会。
- 能输出 P0/P1/P2 功能。
- 能提出合规、隐私、偏见、公平性等风险。
- 用户反馈为“有用”，说明结构化方式比第一次更有价值。

关键问题：

- 推荐 MVP 为 `AI-Powered Medical Diagnosis Assistant`，不适合作为当前个人作品集项目的优先方向。
- 医疗诊断助手监管风险高、数据门槛高、验证成本高，不适合短周期实习作品集。
- 证据匹配存在跳跃，例如用“视频生成、编程任务提升”支持医疗诊断助手，逻辑不够严谨。
- 输出关注“从报告衍生另一个产品”，但没有优先考虑当前项目本身：“行业研报智能分析工作台”的迭代方向。

下一步改进：

- Prompt 应明确优先推荐低监管、轻量、可由个人在 1-4 周内实现的 AI 应用 MVP。
- 不优先推荐医疗、金融、法律、自动驾驶等高监管场景。
- 优先围绕“研报分析、知识工作、产品洞察、决策支持、学习辅助”等低风险场景。

### 4.4 文档问答

本次问答测试问题为：

```text
这份研报认为 AI Agent 商业化的关键障碍是什么？
```

模型回答认为主要障碍在于缺少有效的评估方法来测试前沿 AI 系统和 AI Agent 的研发能力。

有效输出：

- 回答聚焦，不再罗列过多行业。
- 能说明证据来自相关片段。
- 能指出缺失信息：报告没有提供其他商业化阻碍或解决方案的具体信息。

不足：

- 输出中仍有部分格式和编码显示问题，需要注意复制结果时的编码。
- 引用片段仍需要人工判断是否真正支持结论。

下一步改进：

- 增加引用片段高亮。
- 增加“证据强度：强/中/弱”字段。

## 5. V0.1 与 V0.2 对比

| 维度 | V0.1 表现 | V0.2 表现 | 结论 |
| --- | --- | --- | --- |
| 摘要 | 能概括，但泛 | 能区分事实和推断，但用户仍觉得没用 | 需要更贴近产品任务 |
| 术语解释 | 偏百科 | 更贴近产品/商业分析 | 明显改善 |
| 产品洞察 | 发散，缺少流程 | 结构完整，但推荐方向高监管 | 结构改善，方向需约束 |
| 问答 | 容易罗列 | 更聚焦，能说明缺失信息 | 明显改善 |
| 反馈闭环 | 无 | 有用/没用反馈可记录 | 已建立最小反馈闭环 |

## 6. 本轮结论

V0.2 已经从“能生成内容的 Demo”升级为“具备 Prompt 迭代和反馈记录的 AI 产品原型”。

这轮最重要的收获是：Prompt 不仅要让模型输出完整结构，还要约束模型选择适合当前产品阶段的方向。对于个人作品集项目，最优 MVP 不应该是医疗诊断、金融风控、自动驾驶这类高监管方向，而应该是低风险、可验证、能在短时间内做出 Demo 和用户测试的方向。

因此，下一轮 Prompt 迭代的重点是：

- 优先推荐适合个人作品集的轻量 MVP。
- 避免高监管、高数据门槛、高验证成本场景。
- 把产品洞察更多地服务于当前项目本身的迭代，而不是发散成另一个难以落地的大产品。

## 7. 下一步行动

### Prompt 迭代

在产品洞察 Prompt 中增加：

```text
Prefer lightweight, low-regulation, portfolio-friendly MVP ideas that can be built by one person in 1-4 weeks.
Avoid recommending high-regulation domains such as medical diagnosis, financial advice, legal advice, autonomous driving, or safety-critical decision systems as the first MVP direction.
Prioritize opportunities related to report analysis, knowledge work, product insight generation, decision support, learning, and workflow efficiency.
```

### 第三次测试重点

第三次测试仍可使用 HAI AI Index Report 2025，重点观察：

- 产品洞察是否还会推荐医疗诊断助手。
- 是否会回到更适合本项目的方向，例如行业研报分析助手、AI 产品机会发现工具、AI 风险监测助手。
- 摘要是否能输出“产品经理最应关注的 3 个结论”。

