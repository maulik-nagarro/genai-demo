import json
import time

from chatbot import Chatbot

IN_FILE = "evaluation/questions.json"
OUT_FILE = "evaluation/results.json"

with open(IN_FILE, encoding="utf-8") as f:
    questions = json.load(f)

bot = Chatbot(k=5, max_turns=4)
results = []

for q in questions:
    print(f"[{q["id"]}/{len(questions)}] {q["question"]}")

    start = time.time()
    out = bot.ask(q["question"])
    elapsed = time.time() - start

    results.append({
        "id": q["id"],
        "type": q["type"],
        "question": q["question"],
        "search_query": out["search_query"],
        "answer": out["answer"],
        "reference": q["reference"],
        "expected_sources": q["expected_sources"],
        "contexts": [c["text"] for c in out["chunks"]],
        "retrieved": [
            {
                "chunk_id": c["chunk_id"],
                "paper": c["paper"],
                "pages": c["pages"],
                "score": round(c["score"], 3)
            }
            for c in out["chunks"]
        ]
    })

    with open(OUT_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    if out["search_query"] != q["question"]:
        print(f" rewritten: {out["search_query"]}")
    print(f"  answer: {out["answer"][:150]}..")
    print(f"  {elapsed:.0f}s\n")

print(f"Saved {len(results)} results to {OUT_FILE}")