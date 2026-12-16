# Building with the Claude API — Coursework & Labs

Hands-on Jupyter notebooks and reference implementations tracking progress through Anthropic's **Building with the Claude API** course on Claude Academy (Lessons 1–67).

> **Status:** In progress — completed hands-on labs through **Lesson 56** (MCP module) and actively progressing through **Lesson 59 of 67** (*Claude Code in action*) on Claude Academy (conceptual walkthrough for the final module; starter project archive is not provided on the lesson page).

---

## Repository Contents

| Notebook / File | Lessons Covered | Key Topics & Implementations |
| :--- | :--- | :--- |
| `001_prompting.ipynb` | Lessons 1–21 | Core Messages API fundamentals, system prompts, temperature & `stop_sequences`, streaming responses, structured outputs, prompt engineering techniques, and `PromptEvaluator` evaluation workflows |
| `002_tool_use.ipynb` | Lessons 22–25 | Tool-use foundations, JSON Schema definitions via `ToolParam`, custom tool implementation (`get_current_datetime`), inspecting `tool_use` content blocks, and handling multi-block assistant responses |
| `003_multi_turn_tools.ipynb` | Lessons 26–29 | Refactored multi-turn conversation helpers (`add_user_message`, `add_assistant_message`, `chat`, `text_from_message`), single and multi-tool execution loops (`run_tool`, `run_tools`, `run_conversation` with `get_current_datetime`, `add_duration_to_datetime`, and `set_reminder`), `InputJsonEvent` chunk streaming (`partial_json`, `snapshot`), `eager_input_streaming`, and `ValueError` guards for malformed JSON |
| `001_web_search.ipynb` | Lesson 30 | Built-in `web_search` server-side tool (`web_search_20250305`), `max_uses`, `allowed_domains` filtering, and surfacing source citations |
| `002_embeddings.ipynb` | Lessons 34–35 | Text chunking strategies (`chunk_by_section`) and generating dense vector embeddings via Voyage AI (`voyage-4-lite`) |
| `003_vectordb.ipynb` | Lesson 36 | End-to-end semantic RAG flow with `VectorIndex` (cosine/Euclidean distance) and `report.md` |
| `004_bm25.ipynb` | Lesson 37 | Lexical search with `BM25Index` (TF-IDF weighting, `k1=1.5`, `b=0.75`) for exact identifier recall (`INC-2023-Q4-011`) |
| `005_hybrid.ipynb` | Lesson 38 | Multi-index `Retriever` combining `VectorIndex` and `BM25Index` via **Reciprocal Rank Fusion (RRF)** (`k_rrf=60`) |
| `001_thinking.ipynb` | Lesson 39 | Extended thinking (`budget_tokens >= 1024`, `max_tokens > budget_tokens`), cryptographic `signature` verification, and `redacted_thinking` test-trigger handling |
| `002_images.ipynb` | Lesson 40 | Multimodal vision with base64 `image` + `text` blocks, token sizing, and 5-step satellite property wildfire risk assessment |
| `mcp/mcp_server.py` & `mcp/mcp_client.py` | MCP Module (through Lesson 56) | MCP server tools (`read_doc_contents`, `edit_document`), resources (`docs://documents`, `docs://documents/{doc_id}`), prompt (`format` / `format_document`), and client helpers (`list_tools`, `call_tool`, `list_resources`, `read_resource`, `list_prompts`, `get_prompt`) |
| `report.md` | Lessons 34–38 | Multi-section Annual Interdisciplinary Research Review used across RAG, BM25, and hybrid retrieval notebooks |
| `images/` | Lesson 40 | Sample satellite property imagery (`prop1.png` through `prop7.png`) for wildfire risk evaluation |

---

## Progress Tracker

- [x] **Lessons 1–21 (`001_prompting.ipynb`):** Core Messages API, system prompts, temperature, structured outputs, and `PromptEvaluator` workflows
- [x] **Lessons 22–25 (`002_tool_use.ipynb`):** Tool definitions (`ToolParam`), `get_current_datetime`, and multi-block message handling
- [x] **Lessons 26–28 (`003_multi_turn_tools.ipynb`):** Multi-turn tool-use conversation loops (`run_tool`, `run_tools`, `run_conversation`) and multi-tool chaining
- [x] **Lesson 29 (`003_multi_turn_tools.ipynb`):** Fine-grained tool calling (`InputJsonEvent`, `partial_json`, `snapshot`, `eager_input_streaming`, and client-side `ValueError` handling)
- [x] **Lessons 30–33 (`001_web_search.ipynb` & Built-in Tools):** Built-in `web_search` with domain filtering/citations, text editor tool, bash tool, and code execution
- [x] **Lessons 34–38 (`002_embeddings.ipynb`, `003_vectordb.ipynb`, `004_bm25.ipynb`, `005_hybrid.ipynb`):** Chunking, Voyage AI embeddings, `VectorIndex` semantic RAG, `BM25Index` lexical search, and RRF multi-index hybrid retrieval
- [x] **Lesson 39 (`001_thinking.ipynb`):** Extended thinking (`budget_tokens`, `signature`, `redacted_thinking`)
- [x] **Lesson 40 (`002_images.ipynb` & `images/`):** Multimodal image blocks, token calculation, and multi-step satellite wildfire risk prompting
- [x] **Lessons 41–56 (PDFs, Prompt Caching & Model Context Protocol):** Completed MCP server/client tools, resources, and prompts (`mcp_server.py`, `mcp_client.py`) and passed the MCP module quiz
- [x] **Lessons 57–58 (*Anthropic apps* & *Claude Code setup*):** Reviewed Claude Code and Computer Use agent case studies; installed and verified Claude Code CLI login flow
- [ ] **Lessons 59–67 (Conceptual Walkthrough):** *Claude Code in action* (Lesson 59) through Computer Use and final agent architecture wrap-up *(in progress)*

---

## Setup & Prerequisites

1. **Python Environment:** Python 3.11+ with `anthropic`, `voyageai`, `python-dotenv`, and `jupyter` installed:
   ```bash
   pip install anthropic voyageai python-dotenv jupyter
   ```
2. **Environment Variables:** Create a `.env` file in the repository root (excluded via `.gitignore`) with your API keys:
   ```env
   ANTHROPIC_API_KEY=your_api_key_here
   VOYAGE_API_KEY=your_voyage_api_key_here
   ```
3. **Run Notebooks:** Launch Jupyter or VS Code, select your Python kernel, and run cells top-to-bottom.

---

## Additional Implementation Notes

- **Voyage AI Free-Tier Rate Limits:** `005_hybrid.ipynb` defaults to `voyage-4-lite` (200M free tokens) and batches all section chunks into a single `retriever.add_documents(...)` API call so runs stay well within Voyage AI's **3 RPM / 10K TPM** limit on accounts without a billing method on file.
- **Extended Thinking Guardrails:** Always ensure `max_tokens` exceeds `thinking.budget_tokens`, preserve both `thinking` and `redacted_thinking` blocks in multi-turn histories, and evaluate prompts without thinking enabled first.
- **Vision Prompting:** Multi-step rubrics (residence identification, canopy overhang percentage, fuel ladders, defensible space, and 1–4 risk scoring) significantly outperform single-line image prompts.
- **Claude Code Workflows & Notes (Lesson 59 — *Claude Code in action*):**
  - **Collaborative Partner & Memory (`CLAUDE.md`):** Run `/init` (optionally with focus instructions, such as MCP tool conventions) to generate `CLAUDE.md` across **Project** (shared in git), **Local** (personal, git-ignored), and **User** (cross-project) scopes. Use `/memory` to edit memory files and `/clear` to reset context between tasks.
  - **Three-Step Feature Workflow:** (1) **Feed Context** by directing Claude to read relevant existing files first, (2) **Plan First** (explicitly without writing code yet), and (3) **Implement** the approved plan.
  - **Test-Driven Development (TDD) Loop:** (1) **Feed Context**, (2) **Brainstorm Test Cases**, (3) **Write Selected Tests**, and (4) **Implement & Iterate** until all tests pass.
