from langchain_ollama import ChatOllama
import json

llm = ChatOllama(model="llama3.2:1b")

prompt = """
Analyse cet avis client :

"Le téléphone est très rapide et la batterie est excellente,
mais la caméra est moyenne."

Retourne uniquement un JSON avec :
- produit
- sentiment
- points_forts
- points_faibles
"""

response = llm.invoke(prompt)

print(response.content)