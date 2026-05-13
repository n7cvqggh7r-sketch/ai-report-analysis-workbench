# Prompt Design Notes

## Design Principles

- Define the role first: a rigorous AI product analysis assistant, not a generic chatbot.
- Force grounding: every answer must be based on the uploaded report content.
- Make the output structure stable, so results are easy to compare and iterate.
- Keep the prompts in English, while asking the model to answer in Simplified Chinese.
- Treat "product insights" as the differentiated feature, not just another PDF summary.

## Prompt Modules

### Structured Summary

Goal: help the user quickly understand the report topic, conclusions, evidence, opportunities, and risks.

Key requirements:

- Summarize market meaning, not only paragraphs.
- Preserve key data and evidence.
- Generate follow-up questions for deeper reading.

### Term Explanation

Goal: lower the barrier to understanding industry reports.

Key requirements:

- Explain in plain language.
- Explain why each term matters.
- Use the report context instead of generic encyclopedia definitions.

### Product Insights

Goal: convert report content into AI product manager thinking.

Key requirements:

- Target users and scenarios
- User pain points
- AI product features
- MVP priority
- Product metrics
- Model capability requirements
- Risk control

### Document Q&A

Goal: let the user ask follow-up questions and see retrieved evidence.

Key requirements:

- Start with the direct answer.
- Then provide supporting evidence.
- Cite chunk IDs.
- Refuse to guess when information is insufficient.

## Iteration Log Template

Use this table whenever you test a report:

| Issue | Prompt Change | Result | Next Step |
| --- | --- | --- | --- |
| Product insights are too generic | Add "derived from the report" and "concrete enough for portfolio" | More grounded suggestions | Test on another report |
| Model invents facts | Add explicit no-invention rule | Fewer unsupported claims | Add answer evaluation |
