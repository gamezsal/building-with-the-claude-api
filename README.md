# Building with the Claude API — Coursework & Labs

Hands-on Jupyter notebooks and reference implementations tracking progress through Anthropic's **Building with the Claude API** course on Claude Academy (Lessons 1–67).

> **Status:** In progress — completed through **Lesson 29 of 67** (*Fine grained tool calling*). Will be updated with remaining modules through Lesson 67.

---

## Repository Contents

| Notebook / File | Lessons Covered | Key Topics & Implementations |
| :--- | :--- | :--- |
| `001_prompting.ipynb` | Lessons 1–21 | Core Messages API fundamentals, system prompts, temperature & `stop_sequences`, streaming responses, structured outputs, prompt engineering techniques, and `PromptEvaluator` evaluation workflows |
| `002_tool_use.ipynb` | Lessons 22–25 | Tool-use foundations, JSON Schema definitions via `ToolParam`, custom tool implementation (`get_current_datetime`), inspecting `tool_use` content blocks, and handling multi-block assistant responses |
| `003_multi_turn_tools.ipynb` | Lessons 26–29 | Refactored multi-turn conversation helpers (`add_user_message`, `add_assistant_message`, `chat`, `text_from_message`), single and multi-tool execution loops (`run_tool`, `run_tools`, `run_conversation` with `get_current_datetime`, `add_duration_to_datetime`, and `set_reminder`), `InputJsonEvent` chunk streaming (`partial_json`, `snapshot`), `eager_input_streaming`, and `ValueError` guards for malformed JSON |

---

## Progress Tracker

- [x] **Lessons 1–21 (`001_prompting.ipynb`):** Core Messages API, system prompts, temperature, structured outputs, and `PromptEvaluator` workflows
- [x] **Lessons 22–25 (`002_tool_use.ipynb`):** Tool definitions (`ToolParam`), `get_current_datetime`, and multi-block message handling
- [x] **Lessons 26–28 (`003_multi_turn_tools.ipynb`):** Multi-turn tool-use conversation loops (`run_tool`, `run_tools`, `run_conversation`) and multi-tool chaining
- [x] **Lesson 29 (`003_multi_turn_tools.ipynb`):** Fine-grained tool calling (`InputJsonEvent`, `partial_json`, `snapshot`, `eager_input_streaming`, and client-side `ValueError` handling)
- [ ] **Lessons 30–67:** Built-in tools (text edit, bash, web search), prompt caching, extended thinking, Model Context Protocol (MCP), and production patterns *(upcoming)*

---

## Setup & Prerequisites

1. **Python Environment:** Python 3.11+ with `anthropic` and `python-dotenv` installed:
   ```bash
   pip install anthropic python-dotenv
   ```
2. **Environment Variables:** Create a `.env` file in the repository root (excluded via `.gitignore`) with your Anthropic API key:
   ```env
   ANTHROPIC_API_KEY=your_api_key_here
   ```
3. **Run Notebooks:** Launch Jupyter or VS Code, select your Python kernel, and run cells top-to-bottom.
