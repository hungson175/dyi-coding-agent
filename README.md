# DIY Coding Agent -- Talk Progression

Live-coding steps for the Friday IT-dept talk. Each script is standalone -- run it, quit, move to the next.

| Step | File | What it adds |
|---|---|---|
| 1 | `s01_most_simple_LLM.py` | One LLM call, no loop, no tools |
| 2 | `s02_interactive_chat.py` | A loop -- but no memory yet |
| 3 | `s03_memory.py` | Memory = resending the whole message history every turn |
| 4 | `s04_simple_tool.py` | One tool: `compute(a, b, operator)` |
| 5 | `s05_debug_simple_tool.py` | Live-debug: unhandled exception in a tool crashes the loop |
| 6 | `s06_magic_function.py` | The model only ever sees the tool's DESCRIPTION, never its code |
| 7 | `s07_bash.py` | One tool: `bash` -- the agent can now touch the real system |
| 8 | `s08_todowrite.py` | `bash` + `todowrite` -- this is `mini-claw-code` |

Reference implementation: `../mini-claw-code` (demoed separately, not part of this numbered progression).

## Setup

```bash
cd dyi-coding-agent && uv sync
uv run python s01_most_simple_LLM.py
```

`.env` already has `DEEPSEEK_API_KEY` copied from `mini-claw-code` (gitignored).
