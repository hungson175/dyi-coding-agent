import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv(override=True)

llm = ChatOpenAI(model="deepseek-v4-flash", base_url="https://api.deepseek.com", api_key=os.getenv("DEEPSEEK_API_KEY"), extra_body={"thinking": {"type": "disabled"}})
user_input = input("You: ")
response = llm.invoke(user_input)
print(response.content)
