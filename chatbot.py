import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

class ChatBot:
    def __init__(self , model="llama-3.1-8b-instant" , max_tokens=500):
        self.model = model
        self.max_tokens = max_tokens
        self.history = []
        self.api_key = os.getenv("GROQ_API_KEY")

    def send_message(self , user_input):
        self.history.append({"role": "user" , "content": user_input})
        payload = {
            "model": self.model,
            "max_tokens" : self.max_tokens,
            "messages" : self.history
        }
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            },
            data = json.dumps(payload)
        )

        data = response.json()
        print(data)
        reply = data["choices"][0]["message"]["content"]
        self.history.append({"role": "assistant", "content": reply})
        return reply
    def clear_history(self):
        self.history = []
        print("Context cleared.")
def main():
    bot = ChatBot()
    print("AI Chatbot ready. Type 'quit' to exit , 'clear' to rest context.\n")
    while True:
        user_input = input("YOU: ").strip()
        if not user_input:
            continue
        if user_input.lower() == "quit":
            break
        if user_input.lower() == "clear":
            bot.clear_history()
            continue
        reply = bot.send_message(user_input)
        print(f"BOT: {reply}\n")
if __name__ == "__main__":
    main()