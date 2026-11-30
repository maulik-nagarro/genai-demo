from llm import chat
from memory import ConversationMemory

REWRITE_PROMPT = """Given the conversation history and a follow-up question, rewrite the follow-up as a standalone question that can be
- Replace words like "it", "that", "they" with what they refer to.
- If the question is already standalone, return it unchanged.
- Return ONLY the rewritten question, nothing else.

Conversation history:
{history}

Follow-up question: {question}

Standalone question:"""

def rewrite_question(question, memory):
    if len(memory) == 0:
        return question

    prompt = REWRITE_PROMPT.format(history=memory.as_text(), question=question)
    result = chat([{ "role": "user", "content": prompt }], temp=0.0)
    rewritten = result["message"]["content"].strip().strip('"')
    return rewritten or question

if __name__ == "__main__":
    memory = ConversationMemory()
    memory.add(
        "What pre-training tasks does BERT use?",
        "BERT uses two pre-training tasks: Masked Language Modeling (MLM) and "
        "Next Sentence Prediction (NSP) [bert, p.4].",
    )

    tests = [
        "How did RoBERTa change that?",
        "How many parameters does GPT-3 have?"
    ]

    for q in tests:
        print("Original: ", q)
        print("Rewritten: ", rewrite_question(q, memory))
        print()