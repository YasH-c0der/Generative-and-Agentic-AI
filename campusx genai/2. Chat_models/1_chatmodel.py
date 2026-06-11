from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="openai/gpt-oss-120b",
             base_url="https://api.groq.com/openai/v1",
             temperature=0)

response = model.invoke("tell me a poem on a small child")
print(response.content)