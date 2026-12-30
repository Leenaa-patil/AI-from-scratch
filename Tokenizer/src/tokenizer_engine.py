from transformers import AutoTokenizer

def load_tokenizer(model):
    tokenizer= AutoTokenizer.from_pretrained(model)
    return tokenizer

def analyze_text(tokenizer, text):
    tokens= tokenizer.tokenize(text)
    token_ids= tokenizer.encode(text, add_special_tokens= False)

    decoded_text = tokenizer.decode(token_ids)

    return{
        "tokens": tokens,
        "token_ids": token_ids,
        "token_count": len(token_ids),
        "decoded_text": decoded_text
    }

def compare_tokenizers(text):
    bert= load_tokenizer("bert-base-uncased")
    gpt= load_tokenizer("gpt2") 

    bert_result= analyze_text(bert, text)
    gpt_result= analyze_text(gpt, text)

    return{
        "BERT (wordpiece)": bert_result,
        "GPT-2 (BPE)": gpt_result
    }