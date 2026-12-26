from sentence_transformers import SentenceTransformer

from loader import load_chunks

model = SentenceTransformer("all-MiniLM-L6-v2")
index = {}


def build_index():
    chunks = load_chunks()
    if not chunks:
        raise SystemExit("Add some .txt files to the docs folder first.")
    index["chunks"] = chunks
    index["vectors"] = model.encode(
        [c["text"] for c in chunks], normalize_embeddings=True
    )