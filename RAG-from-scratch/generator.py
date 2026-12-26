from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

NAME = "google/flan-t5-base"
tokenizer = AutoTokenizer.from_pretrained(NAME)
llm = AutoModelForSeq2SeqLM.from_pretrained(NAME)


def generate(query, hits):
    if not hits:  # nothing passed the score threshold
        return "I don't know. Nothing relevant found in the documents."

    context = "\n".join(h["text"] for h in hits)
    prompt = (
        "Answer the question using the context. If the answer is not there, "
        f"say I don't know.\nQuestion: {query}\nContext: {context}\nAnswer:"
    )
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)
    output = llm.generate(**inputs, max_new_tokens=100)
    answer = tokenizer.decode(output[0], skip_special_tokens=True)
    sources = ", ".join(dict.fromkeys(h["source"] for h in hits))
    return f"{answer}\nRetrieved from: {sources}"