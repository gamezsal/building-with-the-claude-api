# Lesson 33 Reference: Text Chunking Strategies

**Course:** Building with the Claude API (Claude Academy)  
**Module:** Retrieval Augmented Generation (RAG) — Lesson 33 of 67  
**Companion Resource:** `report.zip` -> `report.md` (place in the same working directory as your RAG scripts/notebooks)

---

## Why Text Chunking Matters in RAG

In a Retrieval Augmented Generation (RAG) pipeline, documents are split into smaller chunks before indexing and retrieval so only the most relevant excerpts are injected into Claude's prompt. Poor chunking leads to irrelevant context and inaccurate answers—for example, retrieving a medical research excerpt mentioning an unknown pathogen (`XDR-47`) as a *"bug"* when a user asks *"How many bugs did engineers fix this year?"*

---

## Chunking Strategies & Trade-Offs

| Strategy | How It Splits Text | Best Use Cases | Pros | Cons |
| :--- | :--- | :--- | :--- | :--- |
| **Size-Based Chunking** | Fixed character count (`chunk_size`) with character overlap (`chunk_overlap`) | General fallback; unstructured text, logs, or source code | Simple, fast, works on any document format without structural assumptions | Cuts words mid-sentence; separates headers from body content; loses surrounding context |
| **Structure-Based Chunking** | Document structure markers (e.g., Markdown headings `\n## `) | Well-formatted internal docs, Markdown files, structured reports | Cleanest, semantically cohesive chunks aligned to complete sections | Requires strict formatting guarantees; fails on plain text or unformatted PDFs |
| **Sentence-Based Chunking** | Regex sentence boundaries (`(?<=[.!?])\s+`) grouped by sentence count with sentence overlap | Narrative prose, articles, and general text documents without Markdown headers | Practical middle ground; preserves complete sentences without complex NLP models | Less aware of section hierarchy than structure-based splitting; regex edge cases on abbreviations |
| **Semantic-Based Chunking** | Splits into sentences, then groups consecutive sentences via NLP/embedding similarity | High-precision retrieval over dense, multi-topic documents | Highest topical coherence and chunk relevance | Computationally expensive; higher implementation complexity |

---

## Reference Implementations

### 1. Size-Based Chunking (`chunk_by_char`)

Divides text into fixed character windows (`chunk_size = 150`) with configurable overlap (`chunk_overlap = 20`) so boundary context is preserved across adjacent chunks.

```python
def chunk_by_char(text, chunk_size=150, chunk_overlap=20):
    chunks = []
    start_idx = 0
    while start_idx < len(text):
        end_idx = min(start_idx + chunk_size, len(text))
        chunk_text = text[start_idx:end_idx]
        chunks.append(chunk_text)
        start_idx = (
            end_idx - chunk_overlap if end_idx < len(text) else len(text)
        )
    return chunks
```

### 2. Structure-Based Chunking (`chunk_by_section`)

Splits Markdown documents along level-2 section headings (`\n## `) so each chunk encapsulates an entire logical section.

```python
import re


def chunk_by_section(document_text):
    pattern = r"\n## "
    return re.split(pattern, document_text)
```

### 3. Sentence-Based Chunking (`chunk_by_sentence`)

Splits text at sentence-ending punctuation followed by whitespace and groups consecutive sentences (`max_sentences_per_chunk = 5`) with sentence-level overlap (`overlap_sentences = 1`).

```python
import re


def chunk_by_sentence(text, max_sentences_per_chunk=5, overlap_sentences=1):
    sentences = re.split(r"(?<=[.!?])\s+", text)
    chunks = []
    start_idx = 0
    while start_idx < len(sentences):
        end_idx = min(start_idx + max_sentences_per_chunk, len(sentences))
        current_chunk = sentences[start_idx:end_idx]
        chunks.append(" ".join(current_chunk))
        start_idx += max_sentences_per_chunk - overlap_sentences
        if start_idx < 0:
            start_idx = 0
    return chunks
```

---

## Production Selection Heuristics

1. **Controlled Markdown / Structured Docs:** Start with **Structure-Based Chunking** (`chunk_by_section`) when formatting is guaranteed (such as `report.md`).
2. **Standard Prose & Articles:** Use **Sentence-Based Chunking** (`chunk_by_sentence`) when structure markers are absent but sentence boundaries are intact.
3. **Production Default / Any Content Type:** Use **Size-Based Chunking with Overlap** (`chunk_by_char`) as the most reliable, format-agnostic baseline (including source code and mixed files).

---

## Local Setup Checklist (`report.md`)

1. Download `report.zip` from the **Downloads** section at the bottom of Lesson 33 (*Text chunking strategies*).
2. Extract `report.md` into your repository workspace (`C:\Users\gamez\Documents\anthropic_course`).
3. Load `report.md` in Python (`Path("report.md").read_text(encoding="utf-8")`) and compare chunk counts and boundary behavior across `chunk_by_char`, `chunk_by_section`, and `chunk_by_sentence`.
