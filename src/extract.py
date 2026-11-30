import json
import os
import pymupdf

PDF_DIR = 'data/pdfs'
OUT_FILE = 'data/extracted_pages.json'

pages = []

for filename in sorted(os.listdir(PDF_DIR)):
    if not filename.endswith('.pdf'):
        continue

    paper = filename.replace(".pdf", "")
    doc = pymupdf.open(f"{PDF_DIR}/{filename}")

    for i, page in enumerate(doc):
        pages.append({
            "paper": paper,
            "page": i + 1,
            "text": page.get_text(),
        })

    print(f"{paper:10} {len(doc):3} pages")

with open(OUT_FILE, "w", encoding="utf-8") as f:
    json.dump(pages, f, ensure_ascii=False, indent=2)

print(f"Saved {len(pages)} pages to {OUT_FILE}")