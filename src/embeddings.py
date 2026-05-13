from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import streamlit as st
import torch
from sentence_transformers import SentenceTransformer


DEFAULT_EMBEDDING_MODEL = "BAAI/bge-small-zh-v1.5"


@dataclass(frozen=True)
class RetrievalHit:
    chunk_id: int
    text: str
    score: float


@dataclass
class VectorIndex:
    chunks: list[str]
    vectors: np.ndarray
    model_name: str


@st.cache_resource(show_spinner=False)
def load_embedding_model(model_name: str = DEFAULT_EMBEDDING_MODEL) -> SentenceTransformer:
    device = "cuda" if torch.cuda.is_available() else "cpu"
    return SentenceTransformer(model_name, device=device)


def _normalize(vectors: np.ndarray) -> np.ndarray:
    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    norms[norms == 0] = 1
    return vectors / norms


def embed_texts(texts: list[str], model_name: str = DEFAULT_EMBEDDING_MODEL) -> np.ndarray:
    model = load_embedding_model(model_name)
    vectors = model.encode(
        texts,
        batch_size=16,
        normalize_embeddings=False,
        show_progress_bar=False,
    )
    return _normalize(np.asarray(vectors, dtype=np.float32))


def build_index(chunks: list[str], model_name: str = DEFAULT_EMBEDDING_MODEL) -> VectorIndex:
    return VectorIndex(chunks=chunks, vectors=embed_texts(chunks, model_name), model_name=model_name)


def retrieve(query: str, index: VectorIndex, top_k: int = 5) -> list[RetrievalHit]:
    query_vector = embed_texts([query], index.model_name)[0]
    scores = index.vectors @ query_vector
    top_indices = np.argsort(scores)[::-1][:top_k]
    return [
        RetrievalHit(
            chunk_id=int(idx),
            text=index.chunks[int(idx)],
            score=float(scores[int(idx)]),
        )
        for idx in top_indices
    ]
