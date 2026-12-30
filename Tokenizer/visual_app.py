
import streamlit as st

from src.tokenizer_engine import load_tokenizer, analyze_text


st.set_page_config(
    page_title="Tokenizer Explorer",
    layout="wide"
)


@st.cache_resource
def get_tokenizers():
    bert = load_tokenizer("bert-base-uncased")
    gpt = load_tokenizer("gpt2")
    return bert, gpt


def show_tokens(tokens):
    token_text = " ".join(
        f"`{token}`" for token in tokens
    )
    st.markdown(token_text)


st.title("Tokenizer Explorer")

st.write(
    "Enter a sentence and see how BERT and GPT-2 "
    "break it into smaller pieces."
)

text = st.text_area(
    "Your text",
    placeholder="Example: I am learning about language models."
)

if st.button("Explore tokens"):

    if not text.strip():
        st.warning("Enter some text first.")

    else:
        try:
            with st.spinner("Tokenizing..."):
                bert, gpt = get_tokenizers()

                bert_result = analyze_text(bert, text)
                gpt_result = analyze_text(gpt, text)

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("BERT")
                st.caption("WordPiece")

                st.metric(
                    "Number of tokens",
                    bert_result["token_count"]
                )

                show_tokens(bert_result["tokens"])

                with st.expander("Show token IDs"):
                    for token, token_id in zip(
                        bert_result["tokens"],
                        bert_result["token_ids"]
                    ):
                        st.write(f"{token} → {token_id}")

            with col2:
                st.subheader("GPT-2")
                st.caption("Byte-level BPE")

                st.metric(
                    "Number of tokens",
                    gpt_result["token_count"]
                )

                show_tokens(gpt_result["tokens"])

                with st.expander("Show token IDs"):
                    for token, token_id in zip(
                        gpt_result["tokens"],
                        gpt_result["token_ids"]
                    ):
                        st.write(f"{token} → {token_id}")

            st.divider()

            st.subheader("What changed?")

            difference = abs(
                bert_result["token_count"] -
                gpt_result["token_count"]
            )

            st.write(
                f"BERT produced {bert_result['token_count']} tokens, "
                f"while GPT-2 produced {gpt_result['token_count']} tokens."
            )

            st.write(
                f"The difference is {difference} token(s)."
            )

            st.caption(
                "Different tokenizers can split the same text differently."
            )

        except Exception as error:
            st.error(f"Unable to analyze text: {error}")
