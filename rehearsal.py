import os
import json
import subprocess
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool

load_dotenv(override=True)

@tool
def bash(command: str) -> str:
	"""Execute a bash command and return the output. Use this tool to run shell commands, inspect files, install packages, run tests, and interact with the system."""
	result = subprocess.run(command, shell=True, capture_output=True, text=True, stdin=subprocess.DEVNULL)
	output = result.stdout
	if result.stderr:
		output += "\nSTDERR:\n" + result.stderr
	return output or "(no output)"

@tool
def todowrite(todos: list[dict]) -> str:
	"""Create and manage a structured task list for the current session. Each todo has: content (str), status ('pending'|'in_progress'|'completed'), activeForm (str). Use for complex multi-step tasks (3+ steps); only one task should be in_progress at a time."""
	return "Todos have been modified successfully. Ensure that you continue to use the todo list to track your progress."

tools = [bash, todowrite]
MODEL = "deepseek-v4-flash"
# MODEL = "deepseek-v4-pro"
THINKING = {"type": "disabled"}
# THINKING = {"type": "enabled"}
llm = ChatOpenAI(model=MODEL, base_url="https://api.deepseek.com", api_key=os.getenv("DEEPSEEK_API_KEY"), extra_body={"thinking": THINKING}).bind_tools(tools)
tools_by_name = {t.name: t for t in tools}

LOG_MAX = 120
STATUS_MARK = {
	"pending": "[ ]",
	"in_progress": "[~]",
	"completed": "[x]",
}

def clip(s, n=LOG_MAX):
	s = str(s).replace("\n", "\\n")
	return s if len(s) <= n else s[:n] + "..."

def print_todos(todos):
	print("  ┌─ todos ─────────────────────────")
	if not todos:
		print("  │ (empty)")
	else:
		for i, t in enumerate(todos, 1):
			mark = STATUS_MARK.get(t.get("status", ""), "[?]")
			content = t.get("content", "")
			active = t.get("activeForm", "")
			line = f"  │ {i}. {mark} {content}"
			if active and t.get("status") == "in_progress":
				line += f"  ← {active}"
			print(line)
	print("  └─────────────────────────────────")

def log_tool_call(tc):
	name, args = tc["name"], tc["args"]
	if name == "todowrite":
		print(f"  → todowrite")
		print_todos(args.get("todos", []))
		return
	print(f"  → {name} {clip(json.dumps(args, ensure_ascii=False))}")

def log_tool_result(name, result):
	if name == "todowrite":
		print("  ← ok")
		return
	print(f"  ← {clip(result)}")

messages = [SystemMessage(content="You are a helpful assistant with access to bash and todowrite tools. For any multi-step task, plan it with todowrite first, then execute step by step with bash, marking each todo done as you go.")]

def chat(user_input: str):
	messages.append(HumanMessage(content=user_input))
	step = 0
	while True:
		step += 1
		response = llm.invoke(messages)
		messages.append(response)

		if not response.tool_calls:
			return response.content

		print(f"\n── step {step} · {len(response.tool_calls)} tool call(s) ──")
		for i, tc in enumerate(response.tool_calls, 1):
			print(f"  [{i}/{len(response.tool_calls)}]")
			log_tool_call(tc)
			result = tools_by_name[tc["name"]].invoke(tc["args"])
			log_tool_result(tc["name"], result)
			messages.append(ToolMessage(content=str(result), tool_call_id=tc["id"]))

print("--- Two Tools: bash + todowrite (this is mini-claw-code) ---")
print("Try: 'create 3 empty files a.txt, b.txt, c.txt one by one'")
print("Type 'quit' to exit\n")

while True:
	user_input = input("You: ")
	if user_input.strip().lower() == "quit":
		break
	print(f"\nAI: {chat(user_input)}\n")
