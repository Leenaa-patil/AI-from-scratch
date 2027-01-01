# Prompt Engineering

## 1. Anatomy of a Good Prompt

A well-structured prompt can contain the following components:

| Component | Purpose |
|---|---|
| Role | Defines the model's intended role |
| Context | Provides relevant background information |
| Task | Specifies what the model needs to do |
| Constraints | Defines limitations and requirements |
| Output Format | Specifies the expected response structure |

## 2. Prompting Techniques

### 2.1 Zero-Shot Prompting

Asks the model to perform a task without providing any examples.

**Example:** Asking an LLM to classify an email without showing it any previous classification examples.

### 2.2 Few-Shot Prompting

Provides a small number of input-output examples to demonstrate the expected behaviour before asking the model to perform a similar task.

**Key idea:** The model uses examples provided in the prompt as context. Its underlying model weights are not updated.

### 2.3 Role Prompting

Assigns a specific role or persona to guide the model's response style and behaviour.

**Example:** Asking the model to act as a beginner-friendly Python tutor.

### 2.4 Chain-of-Thought Prompting

Encourages structured problem-solving by requesting intermediate steps, calculations, and explanations.

**Key idea:** Breaking a problem into smaller reasoning steps can make the resulting explanation easier to inspect and verify.

### 2.5 Structured Output Prompting

Instructs the model to generate responses in a predefined format, such as JSON.

**Key idea:** Structured responses make it easier to integrate LLM outputs into applications and automated workflows.

### 2.6 Prompt Decomposition

Breaks a complex task into smaller, simpler subtasks.

**Key idea:** Each subtask can be handled independently, making complex workflows easier to manage.

### 2.7 Self-Consistency

Generates multiple independent candidate answers and compares their results to identify a consistent answer.

**Key idea:** Agreement across independent outputs can improve reliability for certain reasoning tasks, although it does not guarantee correctness.

### 2.8 Prompt Chaining

Connects multiple LLM calls where the output of one prompt becomes the input to the next.

**Example:**

1. Generate a summary of an article.
2. Extract key points from the summary.
3. Convert the key points into a structured report.

### 2.9 Prompt Injection and Prompt Security

Explores how malicious instructions can attempt to manipulate an LLM or override its intended behaviour.

Important considerations:

- Treat user-provided content as untrusted input.
- Separate instructions from external data.
- Validate model outputs.
- Avoid exposing sensitive information.
- Apply appropriate access controls outside the LLM.

## 3. Practical Implementation

**Provider:** Groq API

**Model:** `openai/gpt-oss-120b`

**Language:** Python

The prompting techniques are explored through individual experiments to understand how different prompt structures influence model outputs.

## 4. Key Takeaways

- Clear instructions improve the usefulness of LLM responses.
- Zero-shot and few-shot prompting provide different levels of guidance.
- Role prompting helps establish the intended response behaviour.
- Structured output makes LLM responses easier to process programmatically.
- Prompt decomposition and chaining help organise complex tasks.
- Self-consistency allows comparison between multiple candidate answers.
- Prompt security is essential when building real-world LLM applications.

## Technologies Used

- Python
- Groq API
- `groq`
- `python-dotenv`
