from src.tokenizer_engine import compare_tokenizers

# tokenizer= load_tokenizer("bert-base-uncased")
text= "lessggooo gangg"


results = compare_tokenizers(text)
for model, result in results.items():
    print("\n------------------------------")
    print(f"Model: {model}")

    print("\n Tokens:", result["tokens"])
    print("Token IDs:", result["token_ids"])
    print("Token count:", result["token_count"])
    print("Decoded text:", result["decoded_text"])