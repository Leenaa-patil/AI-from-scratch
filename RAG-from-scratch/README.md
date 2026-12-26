# RAG from Scratch

A small Retrieval-Augmented Generation system that answers questions from local `.txt` files.

## How it works
1. **Load and chunk:** files are split into 150-word chunks with 30-word overlap.
2. **Embed:** chunks are embedded with `all-MiniLM-L6-v2`.
3. **Retrieve:** NumPy cosine similarity picks the top 3 chunks.
4. **Generate:** `google/flan-t5-base` answers using those chunks.

## Project structure
- `loader.py`: loading and chunking
- `store.py`: embeddings and in-memory index
- `retriever.py`: semantic search
- `generator.py`: answer generation
- `main.py`: command line app
- `evals.py`: retrieval evaluation
- `docs/`: source documents

## Setup
    pip install sentence-transformers transformers numpy
    python main.py

## Evaluation
On 15 short sample documents and 15 questions:

| Metric | k=1 | k=3 |
|---|---|---|
| Hit rate | 1.00 | 1.00 |
| MRR | 1.00 | 1.00 |

These scores are optimistic: each document covers a distinct topic, and the
questions were written with the documents in view. They do not measure answer quality.

## Limitations
- Supports only `.txt` files.
- Documents are re-embedded on every run.
- The small language model can give short or wrong answers.
- The sample medical documents are unverified test data, not medical advice.
