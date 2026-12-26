from generator import generate
from retriever import retrieve
from store import build_index

if __name__ == "__main__":
    build_index()
    while True:
        query = input("\nAsk (or 'quit'): ").strip()
        if query.lower() == "quit":
            break
        if query:
            print(generate(query, retrieve(query)))