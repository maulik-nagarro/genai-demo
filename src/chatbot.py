import time
from llm import chat
from memory import ConversationMemory
from rag import SYSTEM_PROMPT, format_context
from retriever import Retriever
from rewrite import rewrite_question

class Chatbot:
    def __init__(self, k=5, max_turns=4):
        self.retriever = Retriever()
        self.memory = ConversationMemory(max_turns=max_turns)
        self.k = k

    def ask(self, question):
        search_query = rewrite_question(question, self.memory)
        chunks = self.retriever.search(search_query, self.k)
        context = format_context(chunks)

        messages = [{ "role": "system", "content": SYSTEM_PROMPT }]
        messages += self.memory.as_message()
        messages.append({
            "role": "user",
            "content": f"Context:\n{context}\n\nQuestion: {question}"
        })

        result = chat(messages)
        answer = result["message"]["content"]

        self.memory.add(question, answer)

        return {
            "question": question,
            "search_query": search_query,
            "answer": answer,
            "chunks": chunks
        }

if __name__ == "__main__":
    print("Loading...")
    bot = Chatbot()
    print("Ask me something")

    while True:
        question = input("You: ").strip()
        if not question:
            continue
        if question.lower() in ("exit", "quit"):
            break
        
        start = time.time()
        result = bot.ask(question)
        elapsed = time.time() - start
        print(f"Bot: {result['answer']}")

        if result["search_query"] != question:
            print(f"  Searched for: {result['search_query']}")

        print(f"\nBot: {result['answer']}")

        sources = ", ".join(f"{c['paper']} p.{c['pages'][0]}" for c in result['chunks'])
        print(f" [soruces: {sources} | {elapsed:.0f}s | memory: {len(bot.memory)}/4 turns] ")


        