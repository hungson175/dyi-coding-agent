import os
import json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool

load_dotenv(override=True)

@tool
def compute(a: int, b: int, operator: str) -> str:
	"""Compute a math operation on two integers. operator is one of: +, -, *, /"""
	if operator == "+":
		return str(a + b)
	if operator == "-":
		return str(a - b)
	if operator == "*":
		return str(a * b)
	if operator == "/":
		return str(a / b)  # try "what is 5 / 0" live -- unhandled ZeroDivisionError crashes the whole loop
	return f"Unknown operator: {operator}"

tools = [compute]
llm = ChatOpenAI(model="deepseek-v4-flash", base_url="https://api.deepseek.com", api_key=os.getenv("DEEPSEEK_API_KEY")).bind_tools(tools)
tools_by_name = {t.name: t for t in tools}

messages = [SystemMessage(content="You are a helpful assistant with access to a compute tool.")]

def chat(user_input: str):
	messages.append(HumanMessage(content=user_input))
	while True:
		response = llm.invoke(messages)
		messages.append(response)

		if not response.tool_calls:
			return response.content

		for tc in response.tool_calls:
			print(f"  [Tool: {tc['name']}] {json.dumps(tc['args'], ensure_ascii=False)}")
			result = tools_by_name[tc["name"]].invoke(tc["args"])
			print(f"  [Result] {result}")
			messages.append(ToolMessage(content=str(result), tool_call_id=tc["id"]))

print("--- Debug the Simple Tool (non-reasoning model) ---")
print("Ask: 'what is 5 divided by 0' -- watch it crash, then fix compute() to catch the error")
print("and return it as a string instead of raising, so the model can see it and self-correct.")
print("Type 'quit' to exit\n")

while True:
	user_input = input("You: ")
	if user_input.strip().lower() == "quit":
		break
	print(chat(user_input))
