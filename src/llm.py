import json
import time
import urllib.request

OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"
LLM_MODEL = "qwen2.5:7b"

def chat(messages, temp = 0.1, num_ctx=8192):
    payload = {
        "model": LLM_MODEL,
        "messages": messages,
        "stream": False,
        "options": { "temperature": temp, "num_ctx": num_ctx }
    }

    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        OLLAMA_CHAT_URL, data=body, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(request, timeout=600) as response:
        return json.loads(response.read())

if __name__ == "__main__":
    messages = [
        { "role": "system", "content": "You are a helpful assistant. Answer in 2-3 sentences."},
        { "role": "user", "content": "What is masked langunage modeling?" }
    ]

    start = time.time()
    result = chat(messages)
    elapsed = time.time() - start

    print(result["message"]["content"])
    print()

    tokens = result["eval_count"]
    gen_seconds = result["eval_duration"] / 1e9
    print(f"Total time: {elapsed:.1f}s")
    print(f"Generated {tokens} tokens at {tokens / gen_seconds:.1f} tokens/s")