# DIY Coding Agent -- Talk Progression

Live-coding steps for the Friday IT-dept talk. Each script is standalone -- run it, quit, move to the next.

| Step | File | What it adds |
|---|---|---|
| 1 | `steps/s01_most_simple_LLM.py` | One LLM call, no loop, no tools |
| 2 | `steps/s02_interactive_chat.py` | A loop -- but no memory yet |
| 3 | `steps/s03_messages_n_system_prompt.py` | Messages list + system prompt (still no memory) |
| 4 | `steps/s04_memory.py` | Memory = resending the whole message history every turn |
| 5 | `steps/s05_simple_tool.py` | One tool `compute` + agentic `while` (must drain every `tool_calls` or next turn 400s) |
| 5.1 | `steps/s05_simple_tools_1.py` | Same loop, inlined (no `chat()` helper) — makes the agentic `while` the focus |
| 6 | `steps/s06_debug_simple_tool.py` | Live-debug: unhandled exception in a tool crashes the loop |
| 7 | `steps/s07_magic_function.py` | The model only ever sees the tool's DESCRIPTION, never its code |
| 8 | `steps/s08_bash.py` | One tool: `bash` -- the agent can now touch the real system |
| 9 | `steps/s09_todowrite.py` | `bash` + `todowrite` -- this is `mini-claw-code` |
| 10 | `steps/s10_final.py` | Final agent: logging, system prompt file, thinking enabled (4k) |

`main.py` is a copy of `steps/s10_final.py` for convenience (`uv run python main.py`).

Reference implementation: `../mini-claw-code` (demoed separately, not part of this numbered progression).

## Setup

```bash
cd dyi-coding-agent && uv sync
uv run python steps/s01_most_simple_LLM.py
# final agent (same as steps/s10_final.py):
uv run python main.py
```

`.env` already has `DEEPSEEK_API_KEY` copied from `mini-claw-code` (gitignored).
