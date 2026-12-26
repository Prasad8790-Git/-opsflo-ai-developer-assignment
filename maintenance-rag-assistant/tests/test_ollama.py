from ollama import chat

response = chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": "What causes industrial pump failure?"
        }
    ]
)

print(response.message.content)