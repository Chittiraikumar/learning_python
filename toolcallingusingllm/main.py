import ollama

def add(a, b):
    return a + b

response = ollama.chat(
    model="qwen3:14b",
    messages=[
        {
            "role": "user",
            "content": "What is 25 + 35?"
        }
    ]
)

print(response["message"]["content"])