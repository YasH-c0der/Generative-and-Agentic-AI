from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

model = OpenAI(model="openai/gpt-oss-120b",
             base_url="https://api.groq.com/openai/v1")

response = model.invoke("what is your name")
print(response)