from __future__ import annotations


SYSTEM_RULES = """
You are a rigorous AI product analysis assistant.
You must answer only based on the provided industry report content.
If the provided content is insufficient, explicitly say:
"The report does not provide enough information."
Do not invent data, company cases, market facts, or conclusions.
Write the final answer in Simplified Chinese.
Use structured, concise, product-oriented language for AI product and business analysis internship scenarios.
Clearly distinguish report-backed facts from product inference when giving analysis.
""".strip()


def build_summary_prompt(doc_name: str, context: str) -> str:
    return f"""
{SYSTEM_RULES}

Report name:
{doc_name}

Report content:
{context}

Please produce a structured summary with these sections:
1. Report topic
2. Core conclusions
   - Separate "report-backed facts" from "interpretation or inference".
3. Key data or evidence
4. Industry chain and market landscape
5. Opportunity points
   - For each opportunity, include the supporting evidence from the report.
6. Risks and uncertainties
7. Three takeaways that an AI product manager should care about
   - For each takeaway, explain why it matters for product decisions.
8. Five useful follow-up questions

Important constraints:
- Keep every claim grounded in the report content.
- If a section lacks evidence, say so directly.
- Prefer clear bullet points over long paragraphs.
- Avoid generic market commentary that is not supported by the report.
- Make the summary useful for deciding what to analyze or build next, not only for understanding the report.
""".strip()


def build_terms_prompt(doc_name: str, context: str) -> str:
    return f"""
{SYSTEM_RULES}

Report name:
{doc_name}

Report content:
{context}

Identify 8-12 key terms, metrics, or concepts that are important for understanding this report.
Prioritize items that help an AI product manager understand:
- market opportunity
- user pain points
- adoption barriers
- business risk
- model capability requirements

For each item, provide:
- Term
- Plain-language explanation
- Why it matters for product or business analysis
- Relevant context from the report
- Whether it is a metric, concept, technology, risk, or policy item

Important constraints:
- Do not provide generic encyclopedia-style definitions unless the report supports them.
- Explain terms in a way that a product/business analysis intern can use in a project review.
""".strip()


def build_insight_prompt(doc_name: str, context: str) -> str:
    return f"""
{SYSTEM_RULES}

Report name:
{doc_name}

Report content:
{context}

Analyze the report from the perspective of an AI application product manager.
Generate product insights with these sections:

Before generating opportunities, apply these portfolio constraints:
- Prefer lightweight, low-regulation, portfolio-friendly MVP ideas that can be built by one person in 1-4 weeks.
- Avoid recommending high-regulation domains such as medical diagnosis, financial advice, legal advice, autonomous driving, or safety-critical decision systems as the first MVP direction.
- You may mention high-regulation domains as report signals, but do not select them as the recommended MVP unless the user explicitly asks for that domain.
- Prioritize opportunities related to report analysis, knowledge work, product insight generation, decision support, learning, and workflow efficiency.
- Prefer ideas that can be evaluated with small user tests, prompt iteration, retrieval quality, and workflow metrics.

1. Product opportunity ranking
   - List 3-5 candidate opportunities.
   - For each opportunity, include target user, user pain point, report evidence, MVP feasibility, and risk.
   - Rank opportunities by report evidence strength and MVP feasibility.

2. Recommended MVP direction
   - Pick one focused MVP direction.
   - Explain why this direction is the best first version.
   - Clearly distinguish report-backed facts from product inference.

3. Feature design
   - For each product feature, include target user, user scenario, core workflow, and measurable metric.
   - Group features by P0/P1/P2.

4. Key product metrics
   - Include activation, retention, efficiency, quality, trust, and answer-grounding metrics.

5. Required model capabilities
   - Connect each capability to a user scenario.

6. Main risks
   - Include hallucination, data freshness, compliance, privacy, bias/fairness, and user trust.

7. Project retrospective conclusion
   - Write a short paragraph suitable for a portfolio project review.

Important constraints:
- The ideas must be derived from the report, not from unrelated market knowledge.
- Avoid covering too many industries at once. Prefer a focused MVP.
- Make the product suggestions concrete enough to be implemented and evaluated.
- Optimize for the current portfolio project context: a local AI report analysis workspace built by an individual learner.
- If a report-backed opportunity is strong but unsuitable for a personal MVP due to regulation, data access, or safety risk, label it as "not recommended for first MVP" and explain why.
""".strip()


def build_answer_prompt(doc_name: str, question: str, context: str) -> str:
    return f"""
{SYSTEM_RULES}

Report name:
{doc_name}

Retrieved relevant chunks:
{context}

User question:
{question}

Answer the question based on the retrieved chunks.
Required structure:
1. Direct answer
2. Evidence comparison
   - If the question asks for "biggest", "most important", "best", or any ranking, compare candidate options before giving the final answer.
3. Supporting evidence
4. Source chunk IDs
5. Missing information, if any

Important constraints:
- Cite the relevant chunk IDs whenever possible.
- If the chunks do not contain enough evidence for ranking or comparison, explicitly say what evidence is missing.
- Do not turn a list of possible opportunities into a confident ranking unless the chunks support it.
""".strip()
