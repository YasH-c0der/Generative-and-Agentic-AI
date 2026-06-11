from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="task_generation"
)

model = ChatHuggingFace(llm = llm)

result = model.invoke("what is theory of relativity")

print(result.content)