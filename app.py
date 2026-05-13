from __future__ import annotations

import re
import time
from typing import Any

import pandas as pd
import streamlit as st

from src.analytics import init_event_log, log_event
from src.chunking import chunk_text
from src.embeddings import build_index, retrieve
from src.llm import OllamaClient, OllamaError
from src.pdf_loader import extract_pdf_text
from src.prompts import (
    build_answer_prompt,
    build_insight_prompt,
    build_summary_prompt,
    build_terms_prompt,
)


st.set_page_config(
    page_title="研报智能分析工作台",
    page_icon="📊",
    layout="wide",
)


def sidebar_settings() -> tuple[str, str, int, int]:
    with st.sidebar:
        st.header("本地模型")
        base_url = st.text_input("Ollama 地址", value="http://localhost:11434")
        model = st.text_input("模型名称", value="qwen2.5:3b-instruct")
        top_k = st.slider("检索片段数", min_value=3, max_value=10, value=5)
        max_context_chars = st.slider(
            "上下文长度",
            min_value=3000,
            max_value=16000,
            value=8000,
            step=1000,
        )
        st.caption("建议先运行：ollama pull qwen2.5:3b-instruct")
    return base_url, model, top_k, max_context_chars


def init_state() -> None:
    defaults: dict[str, Any] = {
        "doc_name": "",
        "raw_text": "",
        "chunks": [],
        "index": None,
        "summary": "",
        "terms": "",
        "insights": "",
        "qa_history": [],
        "events": init_event_log(),
        "feedbacks": [],
    }
    for key, value in defaults.items():
        st.session_state.setdefault(key, value)


def generate_with_status(client: OllamaClient, prompt: str, label: str) -> str:
    with st.spinner(label):
        started = time.time()
        result = client.generate(prompt)
        log_event(st.session_state.events, label, time.time() - started)
        return result


def add_feedback(module: str, rating: str, note: str, target_id: str) -> None:
    row = {
        "time": time.strftime("%Y-%m-%d %H:%M:%S"),
        "document": st.session_state.doc_name,
        "module": module,
        "target_id": target_id,
        "rating": rating,
        "note": note.strip(),
    }
    st.session_state.feedbacks.append(row)
    log_event(
        st.session_state.events,
        "feedback",
        0,
        {"module": module, "rating": rating, "target_id": target_id},
    )
    st.toast("反馈已记录")


def render_feedback(module: str, target_id: str) -> None:
    st.caption("反馈用于后续 Prompt 迭代")
    note_key = f"feedback_note_{module}_{target_id}"
    note = st.text_input("反馈备注", key=note_key, placeholder="例如：洞察太泛、引用不足、很有用")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("有用", key=f"feedback_up_{module}_{target_id}", use_container_width=True):
            add_feedback(module, "useful", note, target_id)
    with col2:
        if st.button("没用", key=f"feedback_down_{module}_{target_id}", use_container_width=True):
            add_feedback(module, "not_useful", note, target_id)


def render_upload() -> None:
    st.subheader("1. 上传行业研报")
    uploaded = st.file_uploader("选择 PDF 文件", type=["pdf"])
    if not uploaded:
        return

    if st.button("解析研报", type="primary"):
        pdf_bytes = uploaded.read()
        text = extract_pdf_text(pdf_bytes)
        chunks = chunk_text(text)
        if not chunks:
            st.error("没有解析到有效正文。请换一份可复制文本的 PDF，扫描版需要先 OCR。")
            return

        with st.spinner("正在构建本地检索索引..."):
            index = build_index(chunks)

        st.session_state.doc_name = uploaded.name
        st.session_state.raw_text = text
        st.session_state.chunks = chunks
        st.session_state.index = index
        st.session_state.summary = ""
        st.session_state.terms = ""
        st.session_state.insights = ""
        st.session_state.qa_history = []
        log_event(st.session_state.events, "parse_pdf", 0, {"chunks": len(chunks)})
        st.success(f"已解析 {uploaded.name}，生成 {len(chunks)} 个文本片段。")


def require_document() -> bool:
    if not st.session_state.chunks or st.session_state.index is None:
        st.info("先上传并解析一份行业研报。")
        return False
    return True


def joined_context(chunks: list[str], max_chars: int) -> str:
    context = "\n\n".join(f"[片段 {i + 1}]\n{chunk}" for i, chunk in enumerate(chunks))
    return context[:max_chars]


def safe_filename(name: str) -> str:
    base = name.rsplit(".", 1)[0] if name else "report"
    base = re.sub(r"[^\w\u4e00-\u9fff-]+", "-", base).strip("-_")
    return base or "report"


def markdown_table(rows: list[dict[str, Any]], columns: list[str]) -> str:
    if not rows:
        return "暂无记录。\n"

    header = "| " + " | ".join(columns) + " |"
    divider = "| " + " | ".join("---" for _ in columns) + " |"
    body = []
    for row in rows:
        values = []
        for column in columns:
            value = str(row.get(column, "")).replace("\n", "<br>").replace("|", "\\|")
            values.append(value)
        body.append("| " + " | ".join(values) + " |")
    return "\n".join([header, divider, *body]) + "\n"


def build_markdown_report() -> str:
    doc_name = st.session_state.doc_name or "未命名研报"
    exported_at = time.strftime("%Y-%m-%d %H:%M:%S")
    chunk_count = len(st.session_state.chunks)

    lines = [
        f"# {doc_name} 分析报告",
        "",
        "## 1. 报告信息",
        "",
        f"- 文档名称：{doc_name}",
        f"- 导出时间：{exported_at}",
        f"- 文本片段数：{chunk_count}",
        "",
        "## 2. 结构化摘要",
        "",
        st.session_state.summary or "尚未生成结构化摘要。",
        "",
        "## 3. 关键术语解释",
        "",
        st.session_state.terms or "尚未生成术语解释。",
        "",
        "## 4. 产品洞察",
        "",
        st.session_state.insights or "尚未生成产品洞察。",
        "",
        "## 5. 文档问答",
        "",
    ]

    if st.session_state.qa_history:
        for index, item in enumerate(st.session_state.qa_history, start=1):
            lines.extend(
                [
                    f"### 问答 {index}",
                    "",
                    f"**问题：** {item['question']}",
                    "",
                    "**回答：**",
                    "",
                    item["answer"],
                    "",
                    "**检索片段：**",
                    "",
                    markdown_table(item.get("sources", []), ["chunk_id", "score", "preview"]),
                    "",
                ]
            )
    else:
        lines.extend(["暂无问答记录。", ""])

    lines.extend(
        [
            "## 6. 用户反馈记录",
            "",
            markdown_table(
                st.session_state.feedbacks,
                ["time", "document", "module", "target_id", "rating", "note"],
            ),
            "",
            "## 7. MVP 使用日志",
            "",
            markdown_table(
                st.session_state.events,
                ["time", "event", "elapsed_seconds", "module", "rating", "target_id", "chunks", "top_k"],
            ),
            "",
        ]
    )

    return "\n".join(lines).strip() + "\n"


def render_analysis(client: OllamaClient, max_context_chars: int) -> None:
    st.subheader("2. 结构化分析")
    if not require_document():
        return

    context = joined_context(st.session_state.chunks[:12], max_context_chars)
    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("生成结构化摘要", use_container_width=True):
            prompt = build_summary_prompt(st.session_state.doc_name, context)
            try:
                st.session_state.summary = generate_with_status(client, prompt, "生成结构化摘要")
            except OllamaError as exc:
                st.error(str(exc))

    with col2:
        if st.button("提取术语解释", use_container_width=True):
            prompt = build_terms_prompt(st.session_state.doc_name, context)
            try:
                st.session_state.terms = generate_with_status(client, prompt, "提取术语解释")
            except OllamaError as exc:
                st.error(str(exc))

    with col3:
        if st.button("生成产品洞察", use_container_width=True):
            prompt = build_insight_prompt(st.session_state.doc_name, context)
            try:
                st.session_state.insights = generate_with_status(client, prompt, "生成产品洞察")
            except OllamaError as exc:
                st.error(str(exc))

    tab1, tab2, tab3 = st.tabs(["摘要", "术语", "产品洞察"])
    with tab1:
        st.markdown(st.session_state.summary or "尚未生成。")
        if st.session_state.summary:
            render_feedback("summary", "latest")
    with tab2:
        st.markdown(st.session_state.terms or "尚未生成。")
        if st.session_state.terms:
            render_feedback("terms", "latest")
    with tab3:
        st.markdown(st.session_state.insights or "尚未生成。")
        if st.session_state.insights:
            render_feedback("insights", "latest")


def render_qa(client: OllamaClient, top_k: int, max_context_chars: int) -> None:
    st.subheader("3. 文档问答")
    if not require_document():
        return

    question = st.text_input(
        "输入你想追问的问题",
        placeholder="例如：这份研报认为 AI Agent 商业化的关键障碍是什么？",
    )
    if st.button("基于研报回答", type="primary") and question.strip():
        hits = retrieve(question, st.session_state.index, top_k=top_k)
        context = joined_context([hit.text for hit in hits], max_context_chars)
        prompt = build_answer_prompt(st.session_state.doc_name, question, context)
        try:
            answer = generate_with_status(client, prompt, "生成问答答案")
        except OllamaError as exc:
            st.error(str(exc))
            return

        qa_id = f"qa_{int(time.time() * 1000)}"
        st.session_state.qa_history.insert(
            0,
            {
                "id": qa_id,
                "question": question,
                "answer": answer,
                "sources": [
                    {
                        "chunk_id": hit.chunk_id + 1,
                        "score": round(hit.score, 4),
                        "preview": hit.text[:240],
                    }
                    for hit in hits
                ],
            },
        )
        log_event(st.session_state.events, "qa", 0, {"top_k": top_k})

    for item in st.session_state.qa_history:
        qa_id = item.get("id", item["question"][:24])
        with st.expander(item["question"], expanded=True):
            st.markdown(item["answer"])
            st.caption("检索片段")
            st.dataframe(pd.DataFrame(item["sources"]), use_container_width=True)
            render_feedback("qa", qa_id)


def render_metrics() -> None:
    st.subheader("4. MVP 数据记录")
    st.caption("这些数据用于产品复盘：功能使用频次、耗时、用户问题类型和反馈记录都可以继续扩展。")
    if not st.session_state.events:
        st.write("暂无记录。")
    else:
        st.dataframe(pd.DataFrame(st.session_state.events), use_container_width=True)

    st.subheader("5. 用户反馈记录")
    if not st.session_state.feedbacks:
        st.write("暂无反馈。")
        return

    feedback_df = pd.DataFrame(st.session_state.feedbacks)
    st.dataframe(feedback_df, use_container_width=True)

    summary = (
        feedback_df.groupby(["module", "rating"])
        .size()
        .reset_index(name="count")
        .sort_values(["module", "rating"])
    )
    st.caption("反馈汇总")
    st.dataframe(summary, use_container_width=True)


def render_export() -> None:
    st.subheader("6. 导出 Markdown 分析报告")
    if not st.session_state.doc_name:
        st.info("先上传并解析一份行业研报。")
        return

    has_content = any(
        [
            st.session_state.summary,
            st.session_state.terms,
            st.session_state.insights,
            st.session_state.qa_history,
        ]
    )
    if not has_content:
        st.info("至少生成摘要、术语、产品洞察或问答中的一项后再导出。")
        return

    report = build_markdown_report()
    filename = f"{safe_filename(st.session_state.doc_name)}-analysis.md"
    st.download_button(
        "下载 Markdown 报告",
        data=report.encode("utf-8"),
        file_name=filename,
        mime="text/markdown",
        use_container_width=True,
    )
    with st.expander("预览导出内容"):
        st.markdown(report)


def main() -> None:
    init_state()
    base_url, model, top_k, max_context_chars = sidebar_settings()
    client = OllamaClient(base_url=base_url, model=model)

    st.title("行业研报智能分析工作台")
    st.caption("面向 AI 产品/商业分析实习场景：把长研报转成摘要、问答、术语解释和产品洞察。")

    render_upload()
    st.divider()
    render_analysis(client, max_context_chars)
    st.divider()
    render_qa(client, top_k, max_context_chars)
    st.divider()
    render_metrics()
    st.divider()
    render_export()


if __name__ == "__main__":
    main()
