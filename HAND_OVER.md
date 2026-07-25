# Hand-over: DIY Coding Agent Talk Prep

## Purpose

Boss (Son) is giving a 1.5hr live-coding talk this coming Friday to the IT department (devs), on building a "Do It Yourself" coding agent from scratch. This directory is the prep workspace.

Source notes (Vietnamese, Boss's own): SBrain `~/data/sbrain/sbrain/DYI-coding-agent.md`.

## Definition of Done (from the source doc)

- [ ] Bullet the main live-coding steps -- **done, see table below**
- [ ] Re-run the exact same steps once on a non-reasoning LLM to confirm they behave as intended -- **not yet re-verified end-to-end** (all scripts already target `deepseek-v4-flash`, which IS non-reasoning, but only s01 has actually been run/smoke-tested so far)
- [ ] Get the expense-tracker running **persistently** on `../mini-claw-code` (prompt + system-prompt modification) using dsv4 pro -- **not started**

## What exists

### `dyi-coding-agent/steps/` -- the numbered live-coding progression

Each script is standalone and self-contained (no shared prompt files -- easy to diff step-to-step live). Same stack throughout: DeepSeek V4 Flash via `langchain_openai`, tabs for indentation, no comments unless the WHY is non-obvious (matches `mini-claw-code`'s house style).

| Step | File | Teaches | Tested? |
|---|---|---|---|
| 1 | `steps/s01_most_simple_LLM.py` | One LLM call, no loop, no tools | yes -- ran live, got "Paris" |
| 2 | `steps/s02_interactive_chat.py` | A chat loop but with NO memory (intentional -- ask its name, then ask again, watch it forget) | no |
| 3 | `steps/s03_messages_n_system_prompt.py` | `SystemMessage` + `HumanMessage` each turn (like `main.py`) -- still no memory | no |
| 4 | `steps/s04_memory.py` | Memory = resending the entire message history every turn, nothing fancier | no |
| 5 | `steps/s05_simple_tool.py` | One tool `compute(a, b, operator)` + agentic `while` until no more tool calls (one-shot is unsafe: dangling `tool_calls` → next-turn 400) | no |
| 5.1 | `steps/s05_simple_tools_1.py` | Same tool/loop, inlined without `chat()` -- makes the agentic `while` the teaching focus | no |
| 6 | `steps/s06_debug_simple_tool.py` | Same while-loop tool but `/` raises an uncaught `ZeroDivisionError` -- ask "what is 5 divided by 0" live, watch the whole loop crash, then fix it by catching the exception and returning it as a string so the model can see the error and self-correct | no |
| 7 | `steps/s07_magic_function.py` | `magic(n)` tool -- proves the model only ever reacts to the tool's DESCRIPTION text, never its actual implementation | no |
| 8 | `steps/s08_bash.py` | One tool: `bash` -- the agent can now touch the real filesystem/shell | no |
| 9 | `steps/s09_todowrite.py` | `bash` + `todowrite` together -- this IS `mini-claw-code`'s end state, just without the branding | no |

Run any step (from repo root so `.env` is found):
```bash
cd dyi-coding-agent && uv run python steps/s01_most_simple_LLM.py
```
(`uv sync` already done once; `.env` already has `DEEPSEEK_API_KEY` copied over.)

### `../mini-claw-code/` -- reference / separate demo (NOT part of the numbered progression)

Already-working repo: ~68-line agentic loop, `bash` + `todowrite` tools, 3 external prompt files (`prompts/system_prompt.txt`, `prompts/bash.txt`, `prompts/todowrite.txt`), README explains "context engineering" via 3 levers (system prompt / tool descriptions / tool results). This is demoed on its own at the START of the talk (per the DoD notes: "Chay mini-claw-code: ran neon, expense tracker, De expense tracker chay background") -- separate from and before the s01-s09 walkthrough.

## Git state

- `dyi-coding-agent/` has its own git repo (separate from `mini-claw-code/`; the parent `~/dev/coding-agents` is NOT a git repo).
- First commit: `45d1ba3` -- "Add s01-s08 live-coding progression for DIY coding agent talk"
- `.env` is gitignored and untracked (correct -- it holds the copied `DEEPSEEK_API_KEY`).
- Tree was clean as of last check.

## Open tasks (not started)

1. **Smoke-test s02 through s09** end-to-end (only s01 has been run for real).
2. **Persistent expense tracker**: make a prompt (+ system-prompt modification) so the expense tracker keeps running persistently on `mini-claw-code`, using "dsv4 pro" per the DoD note -- exact meaning of "dsv4 pro" (a specific DeepSeek model/tier) needs confirming with Boss if unclear.
3. **Blog edit** (separate side task, referenced in the source doc): edit `reverse-claude-code-blog.md` in `github.com/hungson175/hungson175` -- add a new H2 section after the points under "Three Things Worth Millions" and after "One thing that worth a Billion", about **Bash as the tool** (Boris Cherny's "Sunday he put Bash into the LLM" anecdote, "it's all just history"). Needs a quick web check on the actual Boris Cherny quote/talk before writing it up.
4. Decide what actually goes on-screen during the live talk vs. what's prepped-but-not-shown (e.g. is s06's bug fixed live, or is there a pre-written "after" version to diff against?).

## Gotchas / conventions to preserve

- Tabs, not spaces, for indentation (matches `mini-claw-code/main.py`).
- No comments unless the WHY is genuinely non-obvious (e.g. s06's bug-marker comment is intentional and load-bearing for the live demo -- don't remove it).
- Keep each step minimal and self-contained; don't refactor toward shared modules -- the point is a clean linear diff across s01→s09 during the talk.
