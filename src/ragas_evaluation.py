import json
import time

from langchain_ollama import ChatOllama, OllamaEmbeddings
from ragas import EvaluationDataset, evaluate
from ragas.embeddings import LangchainEmbeddingsWrapper
from ragas.llms import LangchainLLMWrapper
from ragas.metrics import (
    Faithfulness,
    LLMContextPrecisionWithReference,
    LLMContextRecall,
    ResponseRelevancy
)
from ragas.run_config import RunConfig

IN_FILE = "evaluation/results.json"
OUT_FILE = "evaluation/ragas_score.csv"

LIMIT = None

with open(IN_FILE, encoding="utf-8") as f:
    results = json.load(f)

if LIMIT:
    results = results[:LIMIT]

samples = [
    {
        "user_input": r["search_query"],
        "retrieved_contexts": r["contexts"],
        "response": r["answer"],
        "reference": r["reference"]
    }
    for r in results
]

dataset = EvaluationDataset.from_list(samples)

judget_llm = LangchainLLMWrapper(
    ChatOllama(model="qwen2.5:7b", temperature=0, num_ctx=8192)
)
judget_embeddings = LangchainEmbeddingsWrapper(
    OllamaEmbeddings(model="nomic-embed-text")
)

metrics = [
    Faithfulness(),
    ResponseRelevancy(),
    LLMContextPrecisionWithReference(),
    LLMContextRecall()
]

start = time.time()
scores = evaluate(
    dataset=dataset,
    metrics=metrics,
    llm=judget_llm,
    embeddings=judget_embeddings,
    run_config=RunConfig(timeout=900, max_workers=1, max_retries=2),
    raise_exceptions=False
)
elapsed = time.time()-start

df = scores.to_pandas()
df.insert(0, "id", [r["id"] for r in results])
df.insert(1, "type", [r["type"] for r in results])
df.to_csv(OUT_FILE, index=False)


print(df.select_dtypes("number").round(2).to_string(index=False))
print(f"\nTime: {elapsed / 60:.1f} min")
print(f"Saved to {OUT_FILE}")