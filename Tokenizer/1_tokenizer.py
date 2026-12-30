from transformers import AutoTokenizer

tokenizer= AutoTokenizer.from_pretrained("bert-base-uncased")

text= "hwllo world meoww"
tokens= tokenizer.tokenize(text)
token_ids= tokenizer.encode(text)

print("\n Tokens:", tokens)
print("Token IDs:", token_ids)

print("decoded text:", tokenizer.decode(token_ids))