from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.2:1b")

response = llm.invoke(
    "C'est quoi un Agent AI ?"
)

print(response.content)