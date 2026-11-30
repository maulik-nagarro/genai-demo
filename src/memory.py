from collections import deque

class ConversationMemory:
    def __init__(self, max_turns=4):
        self.turns = deque(maxlen=max_turns)

    def add(self, question, answer):
        self.turns.append((question, answer))

    def as_message(self):
        messages = []
        for q, a in self.turns:
            messages.append({ "role": "user", "content": q })
            messages.append({ "role": "assistant", "content": a })
        return messages

    def as_text(self):
        lines = []
        for q, a in self.turns:
            lines.append(f"User: {q}")
            lines.append(f"Assistant: {a}")
        return "\n".join(lines)

    def __len__(self):
        return len(self.turns)

if __name__ == "__main__":
    memory = ConversationMemory(max_turns=4)

    for n in range(1, 7):
        memory.add(f"Question {n}", f"Answer {n}")
        print(f"After turn {n}: {[q for q, _ in memory.turns]}")

    print()
    print(memory.as_text())