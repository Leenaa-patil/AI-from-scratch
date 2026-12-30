# Tokenizer Explorer


The project explores how two tokenizers, BERT and GPT-2, break the same text into tokens. It also shows their token IDs and token counts so one can understand how different tokenization methods work.

## What it does

- Takes text as input.
- Tokenizes it using BERT and GPT-2.
- Displays the tokens and their IDs.
- Compares the number of tokens produced by both tokenizers.
- Shows the decoded text.
- Provides a simple Streamlit interface to explore the results.

## Tokenizers used

- **BERT:** Uses WordPiece tokenization.
- **GPT-2:** Uses Byte-level BPE tokenization.

## Project structure

```text
tokenizer/
├── app.py
├── visual_app.py
├── requirements.txt
├── src/
│   ├── __init__.py
│   └── tokenizer_engine.py
└── tests/
    └── test_tokenizer.py
```

## Setup

Clone the repository:

```bash
git clone <your-repository-url>
cd tokenizer
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

On Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the project

For the basic version:

```bash
python app.py
```

For the Streamlit interface:

```bash
streamlit run visual_app.py
```

## Run tests

```bash
python -m pytest -v
```

## What I learned

- How text is converted into tokens and token IDs.
- The difference between WordPiece and BPE.
- Why different models can produce different token counts for the same text.
- How to use Hugging Face tokenizers.
- Basic testing with pytest.
- Building a simple interface using Streamlit.

Note-This is a learning project, improving it as I learn more about LLMs.
