import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv(override=True)

llm = ChatOpenAI(model="deepseek-v4-flash", base_url="https://api.deepseek.com", api_key=os.getenv("DEEPSEEK_API_KEY"))

messages = [SystemMessage(content="You are a helpful assistant.")]

print("--- Interactive Chat (with memory -- the whole history is resent every turn) ---")
print("Type 'quit' to exit\n")

while True:
	user_input = input("You: ")
	if user_input.strip().lower() == "quit":
		break
	messages.append(HumanMessage(content=user_input))
	response = llm.invoke(messages)
	messages.append(response)
	print(f"AI: {response.content}")
