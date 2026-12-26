import numpy as np

from store import build_index, index, model


def retrieve(query, k=3, min_score=0.3):
    scores = index["vectors"] @ model.encode(query, normalize_embeddings=True)
    top = np.argsort(scores)[::-1][:k]
    print("Top scores:", [round(float(scores[i]), 2) for i in top])
    return [index["chunks"][i] for i in top if scores[i] >= min_score]


if __name__ == "__main__":
    build_index()
    for hit in retrieve(input("Query: ")):
        print(hit["source"], "->", hit["text"][:200])