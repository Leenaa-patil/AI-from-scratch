from pathlib import Path


def chunk_text(text, size=150, overlap=30):
    words = text.split()
    step = size - overlap
    return [" ".join(words[i:i + size]) for i in range(0, len(words), step)]


def load_chunks(folder="docs"):
    chunks = []
    for path in sorted(Path(folder).glob("*.txt")):
        for i, text in enumerate(chunk_text(path.read_text(encoding="utf-8"))):
            chunks.append({"id": f"{path.name}-{i}", "text": text, "source": path.name})
    return chunks


if __name__ == "__main__":
    for chunk in load_chunks():
        print(chunk["id"], "->", chunk["text"][:80])