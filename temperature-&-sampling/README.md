# Temperature & Sampling in LLMs


## 1. Understanding Sampling

LLMs generate text by predicting the probability of the next token based on the preceding context.

**Sampling** is the process of selecting the next token from the model's predicted probability distribution.

Instead of always selecting the most probable token, sampling allows the model to consider other possible tokens.

## 2. Temperature

Temperature controls the randomness of token selection by changing the shape of the probability distribution.

| Temperature | Behaviour |
|:---:|---|
| Low (0.1) | More predictable and focused responses |
| Medium (0.7) | More varied responses |
| High (1.2) | More diverse and potentially unpredictable responses |

- **Low temperature:** Makes the probability distribution sharper, favouring higher-probability tokens.
- **High temperature:** Makes the distribution flatter, allowing lower-probability tokens a greater chance of selection.

> Higher temperature does not make a model smarter. It changes the randomness of its output.

## 3. Top-K Sampling

Top-K sampling restricts the model's choices to the K most probable next tokens.

**Example:**

If K = 3, the model considers only the three highest-probability token candidates when sampling the next token.

This reduces the influence of less probable candidates.

## 4. Top-P Sampling (Nucleus Sampling)

Top-P sampling selects from the smallest group of tokens whose cumulative probability reaches a specified threshold.

**Example:**

If Top-P = 0.9, the model considers the smallest set of candidates whose combined probability is at least 90%.

Unlike Top-K, the number of candidate tokens can change depending on the probability distribution.

## 5. Practical Experiment

### Comparing Temperature Values Using Groq

Implemented a Python experiment to observe how different temperature settings affect LLM-generated responses.

**Experiment configuration:**

- Model: `openai/gpt-oss-120b`
- Provider: Groq
- Input: Same prompt for each experiment
- Temperature values: `0.1`, `0.7`, `1.2`

**Objective:** Compare the generated responses and observe how changing temperature influences output variation.

### Key Observations

- Lower temperatures generally produce more consistent outputs.
- Higher temperatures can produce more diverse outputs.
- The same prompt can generate different responses at different temperature settings.
- Temperature influences token selection, not the model's underlying knowledge.

## Key Takeaways

1. Sampling determines how the next token is selected.
2. Temperature controls the randomness of token selection.
3. Top-K limits the number of candidate tokens.
4. Top-P uses cumulative probability to determine candidate tokens.
5. Sampling parameters help control the balance between predictable and diverse text generation.

## Technologies Used

- Python
- Groq API
- `groq`
- `python-dotenv`
