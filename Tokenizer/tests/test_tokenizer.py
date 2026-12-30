
from src.tokenizer_engine import (
    load_tokenizer,
    analyze_text,
    compare_tokenizers
)


def test_load_tokenizer():
    tokenizer = load_tokenizer("bert-base-uncased")

    assert tokenizer is not None


def test_analyze_text():
    tokenizer = load_tokenizer("bert-base-uncased")

    text = "I love catss"

    result = analyze_text(tokenizer, text)

    assert isinstance(result["tokens"], list)
    assert isinstance(result["token_ids"], list)
    assert isinstance(result["token_count"], int)
    assert result["token_count"] == len(result["token_ids"])
    assert result["decoded_text"].replace(" ", "") == text.lower().replace(" ", "")


def test_compare_tokenizers():
    text = "Hello world"

    result = compare_tokenizers(text)

    assert "BERT (wordpiece)" in result
    assert "GPT-2 (BPE)" in result
    assert result["BERT (wordpiece)"]["token_count"] > 0
    assert result["GPT-2 (BPE)"]["token_count"] > 0
