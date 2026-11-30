import re

def split_sentences(text):
    sentences = re.split(r'\.', text)
    sentences = [sentence.strip() for sentence in sentences if sentence]
    return sentences

def make_chunks(sentences, max_chars=1000, overlap=1):
    chunks = []
    current = []
    current_len = 0

    for page, sent in sentences:
        if current_len + len(sent) > max_chars and len(current) > overlap:
            chunks.append(current)
            current = current[-overlap:] if overlap else []
            current_len - sum(len(s) for _, s in current)

        current.append((page, sent))
        current_len += len(sent)

    if len(current) > overlap or not chunks:
        chunks.append(current)
    
    return chunks

if __name__ == "__main__":
    import json

    IN_FILE = "data/clean_pages.json"
    OUT_FILE = "data/chunks.json"
    MAX_CHARS = 1000
    OVERLAP = 1

    with open(IN_FILE, encoding="utf-8") as f:
        pages = json.load(f)

    papers = {}
    for p in pages:
        papers.setdefault(p["paper"], []).append(p)

    all_chunks = []
    for paper, paper_pages in papers.items():
        sentences = []
        for p in paper_pages:
            for s in split_sentences(p["text"]):
                sentences.append((p["page"], s))

        chunks = make_chunks(sentences, MAX_CHARS, OVERLAP)

        for i, chunk in enumerate(chunks):
            all_chunks.append({
                "chunk_id": f"{paper}_{i:03d}",
                "paper": paper,
                "pages": sorted({pg for pg, _ in chunk}),
                "text": " ".join(s for _, s in chunk),
            })

        print(f"{paper:10} {len(chunks):4} chunks")
    
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        json.dump(all_chunks, f, ensure_ascii=False, indent=2)

    lengths = [len(c["text"]) for c in all_chunks]
    print(f"\nTotal: {len(all_chunks)} chunks")
    print(f"Length: min {min(lengths)}, avg {sum(lengths) // len(lengths)}, max {max(lengths)}")
    print(f"Saved to {OUT_FILE}")
