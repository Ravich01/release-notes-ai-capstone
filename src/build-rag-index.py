"""Build a TF-IDF retrieval index over samples/rag/*.md (stdlib only).

Each "### " item in a rag file is one chunk. The index is written to
samples/rag/index.json. Use --query "text" to print the best matches.

Usage:
  python src/build-rag-index.py                  # rebuild the index
  python src/build-rag-index.py --query "bin scanning"
"""
import argparse
import json
import math
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAG = ROOT / "samples" / "rag"
INDEX = RAG / "index.json"
STOP = set("a an and are as at be by for from in is it of on or the to with".split())


def tokens(text):
    return [t for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOP]


def chunks():
    for path in sorted(RAG.glob("*.md")):
        if path.name == "README.md":
            continue
        title = ""
        current = None
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("## "):
                title = line[3:].strip()
            elif line.startswith("### "):
                if current:
                    yield current
                current = {"file": path.name, "section": title,
                           "heading": line[4:].strip(), "text": []}
            elif current is not None and line.strip():
                current["text"].append(line.strip())
        if current:
            yield current


def build():
    docs = []
    for c in chunks():
        body = " ".join(c["text"])
        docs.append({
            "file": c["file"],
            "section": c["section"],
            "heading": c["heading"],
            "text": body,
            "terms": dict(Counter(tokens(c["heading"] + " " + body))),
        })
    df = Counter()
    for d in docs:
        df.update(d["terms"].keys())
    n = len(docs)
    idf = {t: math.log((1 + n) / (1 + k)) + 1 for t, k in df.items()}
    index = {"documents": docs, "idf": idf}
    INDEX.write_text(json.dumps(index, indent=1, ensure_ascii=False), encoding="utf-8")
    return index


def search(index, query, k=5):
    q = Counter(tokens(query))
    scored = []
    for d in index["documents"]:
        score = 0.0
        norm = math.sqrt(sum((c * index["idf"].get(t, 1)) ** 2 for t, c in d["terms"].items())) or 1
        for t, c in q.items():
            if t in d["terms"]:
                score += d["terms"][t] * index["idf"].get(t, 1) * c * index["idf"].get(t, 1)
        scored.append((score / norm, d))
    scored.sort(key=lambda x: -x[0])
    return [(s, d) for s, d in scored[:k] if s > 0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--query")
    ap.add_argument("-k", type=int, default=5)
    args = ap.parse_args()
    index = build()
    print(f"rag index: {len(index['documents'])} chunks from {len({d['file'] for d in index['documents']})} file(s) -> {INDEX.relative_to(ROOT)}")
    if args.query:
        for score, d in search(index, args.query, args.k):
            print(f"{score:.3f}  [{d['file']}] {d['heading']}")


if __name__ == "__main__":
    main()
