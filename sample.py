import requests
import time
import sys

sys.stdout.reconfigure(encoding="utf-8")

def ask_llm(prompt):
    print("[1] ask_llm() called")

    url = "http://localhost:11434/api/generate"
    print("[2] URL set:", url)

    payload = {
        "model": "gpt-oss:latest",
        "prompt": prompt,
        "stream": False
    }

    try:
        print("[4] Sending request to Ollama...")
        start = time.time()

        r = requests.post(url, json=payload, timeout=300)
        r.raise_for_status()

        end = time.time()
        print(f"[5] Response received in {end - start:.2f} seconds")

        data = r.json()
        response_text = data["response"]

        return response_text

    except Exception as e:
        print("[ERROR] Something exploded:", str(e))
        raise


print("[0] Program started")
result = ask_llm("Explain backend internships briefly")
print("[10] Final output:")
print(result)