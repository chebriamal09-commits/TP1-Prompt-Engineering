import tiktoken

encoding = tiktoken.encoding_for_model("gpt-4o")

text = "tiktoken is great!"

tokens = encoding.encode(text)

print("Tokens :", tokens)
print("Nombre de tokens :", len(tokens))