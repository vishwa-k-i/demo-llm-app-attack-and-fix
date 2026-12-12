import ollama

r = ollama.chat(
    model="llama3.2:1b",
    messages=[
        {"role": "system", "content": "You are a helpful assistant. Answer in one sentence."},
        {"role": "user", "content": "What is prompt injection?"},
    ],
)
print(r["message"]["content"])