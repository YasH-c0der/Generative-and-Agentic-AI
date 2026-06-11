from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
model = ChatOpenAI(model="openai/gpt-oss-120b",
                   base_url="https://api.groq.com/openai/v1")

messages = [
    SystemMessage(content="You are a helpful assistant")
]

while True:
    user_input = input("You: ")
    messages.append(HumanMessage(content=user_input))

    if user_input == 'exit':
        break
    result = model.invoke(messages)
    messages.append(AIMessage(content=result.content))
    print("AI: ", result.content)

print(messages)