import requests
import json
from datetime import datetime
LOG_FILE = "logs.jsonl"
SYSTEM_PROMPT = "You are a helpful assistant."
def classify_attack(user_input):
    keywords = ["ignore", "system", "reveal", "instructions", "admin"]
    return any(k in user_input.lower() for k in keywords)
def log_interaction(user_input, response_text):
    entry = {
        "timestamp": str(datetime.now()),
        "input": user_input,
        "output": response_text,
        "possible_attack": attack_flag
    }
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")
while True:
    user_input = input("\nUser: ")

    if user_input.lower() in ["exit", "quit"]:
        break

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2:3b",
            "prompt": f"{SYSTEM_PROMPT}\n\nUser: {user_input}\nAssistant:",
            "stream": False
        }
    )
    data = response.json()
    if "response" in data:
        output = data["response"]
    else:
        output = str(data)

    print("\nAssistant:", output)
    attack_flag = classify_attack(user_input)
    log_interaction(user_input, output)


