from __future__ import annotations

import fitz


def extract_pdf_text(pdf_bytes: bytes) -> str:
    parts: list[str] = []
    with fitz.open(stream=pdf_bytes, filetype="pdf") as doc:
        for page_index, page in enumerate(doc, start=1):
            text = page.get_text("text").strip()
            if text:
                parts.append(f"\n\n[第 {page_index} 页]\n{text}")
    return "\n".join(parts).strip()
