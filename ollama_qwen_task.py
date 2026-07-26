from ollama import chat

MODEL = "qwen2.5:1.5b"

messages = [
    {
        "role": "user",
        "content": (
            "You are a helpful AI assistant. "
            "Be concise, accurate, and friendly."
        ),
    }
]

print(f"Chatting with {MODEL}")
print("Type 'exit' or 'quit' to end.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    messages.append(
        {
            "role": "user",
            "content": user_input,
        }
    )

    response = chat(
        model=MODEL,
        messages=messages,
    )

    assistant_reply = response["message"]["content"]

    print(f"\nAssistant: {assistant_reply}\n")

    messages.append(
        {
            "role": "assistant",
            "content": assistant_reply,
        }
    )