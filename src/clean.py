import re
import unicodedata

def fix_unicode(text):
    return unicodedata.normalize("NFKC", text)

def join_hypernated(text):
    return re.sub(r"(\w)-\n(\w)", r"\1\2", text)

def drop_lines_without_letters(text):
    lines = text.split("\n")
    kept = [line for line in lines if re.search(r"[A-Za-z]", line)]
    return "\n".join(kept)

def remove_emails(text):
    return re.sub(r"\S+@\S+", "", text)

def join_lines(text):
    return re.sub(r"\s+", " ", text).strip()

def clean_text(text):
    text = fix_unicode(text)
    text = join_hypernated(text)
    text = drop_lines_without_letters(text)
    text = remove_emails(text)
    text = join_lines(text)

    return text

def remove_references(pages):
    result = []
    in_refs = False
    current_paper = None

    for p in pages:
        if p["paper"] != current_paper:
            current_paper = p["paper"]
            in_refs = False
        
        kept_lines = []
        for line in p["text"].split("\n"):
            s = line.strip()
            if s == "References":
                in_refs = True
                continue;
            if in_refs and s.startswith("Appendeix"):
                in_refs = False
            if not in_refs:
                kept_lines.append(line)
            
        result.append({**p, "text": "\n".join(kept_lines)})
    
    return result

if __name__ == "__main__":
    import json

    IN_FILE = "data/extracted_pages.json"
    OUT_FILE = "data/clean_pages.json"
    MIN_CHARS = 100

    with open(IN_FILE, encoding="utf-8") as f:
        pages = json.load(f)

    pages = remove_references(pages)

    clean_pages = []
    for p in pages:
        text = clean_text(p["text"])
        if (len(text)) < MIN_CHARS:
            continue
        clean_pages.append({**p, "text": text})

    with open(OUT_FILE, "w", encoding="utf-8") as f:
        json.dump(clean_pages, f, ensure_ascii=False, indent=2)

    summary = {}
    for p in clean_pages:
        name = p["paper"]
        count, chars = summary.get(name, (0, 0))
        summary[name] = (count + 1, chars + len(p["text"]))

    for name, (count, chars) in summary.items():
        print(f"{name:10} {count:3} pages {chars:0,} chars")

    print(f"\nSaved {len(clean_pages)} pages in {OUT_FILE}")
