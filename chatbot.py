import requests
API_URL = "http://localhost:8000/v1/chat/completions"

def ask_model(messages: list[dict[str,str]])-> str:
    payload = {
        "model":"Qwen/Qwen2.5-1.5B-Instruct",
        "messages": messages,
        "max_tokens":100
    }

    response = requests.post(API_URL,json=payload,timeout=60)
    if not response.ok:
        print("Server error details:", response.text)
        response.raise_for_status()
    data = response.json()
    return data["choices"][0]["message"]["content"]

if __name__ == "__main__":
    messages = []

    while True:
        prompt = input("You: ")

        if prompt.lower() in {"exit", "quit"}:
            print("Bot: Goodbye!")
            break

        messages.append({"role": "user", "content": prompt})
        answer = ask_model(messages)
        messages.append({"role": "assistant", "content": answer})

        print(f"\nBot: {answer}\n")