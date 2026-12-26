from retriever import retrieve
from store import build_index


TESTS = [
    ("What are the symptoms of diabetes?", "diabetes.txt"),
    ("How is a fracture treated?", "fracture.txt"),
]


def evaluate(k=3):
    hits, reciprocal_ranks = 0, 0.0
    for question, expected in TESTS:
        sources = [r["source"] for r in retrieve(question, k)]
        if expected in sources:
            hits += 1
            reciprocal_ranks += 1 / (sources.index(expected) + 1)
        else:
            print("MISS:", question, "->", sources)

    print(f"Hit rate@{k}: {hits / len(TESTS):.2f}")
    print(f"MRR@{k}: {reciprocal_ranks / len(TESTS):.2f}")


if __name__ == "__main__":
    build_index()
    evaluate(k=1)
    evaluate(k=3)