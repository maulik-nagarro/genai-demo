from llm import chat
from retriever import Retriever

SYSTEM_PROMPT = """
You are a research assistant answering questions aout five NLP papers:
Attention Is All you need (transformer), BERT, GPT-3, roberta and t5.

Rules:
- Answer ONLY using the context provided below.
- If the contextdoes not contain the answer, say: "I couldn't find that in the documents."
- Cite the sources you used as [paper, page], for example [bert, p.4]
- Be clear and conside.
"""

def format_context(chunks):
    parts = []
    for n, c in enumerate(chunks, start=1):
        pages = ", ".join(str(p) for p in c["pages"])
        parts.append(f"[{n}] (paper: {c["paper"]}, page: {pages})\n{c['text']}")
    return "\n\n".join(parts)

def answer(question, retriever, k=5):
    chunks = retriever.search(question, k)
    context = format_context(chunks)

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        { "role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}" }
    ]

    result = chat(messages)
    return result["message"]["content"], chunks

if __name__ == "__main__":
    retriever = Retriever()

    question = "What is the capital of France?"
    reply, sources = answer(question, retriever)

    print("Question: ", question)
    print("\nAnswer:\n", reply)
    print("\nRetrieved chunks: ")
    for c in sources:
        print(f" {c['chunk_id']:10} pages {c['pages']} score={c['score']:.3f}")
