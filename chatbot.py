
import ollama

SYSTEM_PROMPT = """
You are a Python Programming Chatbot created by Lavanya.

Answer ONLY questions related to Python programming,
Python coding, Python errors, Python libraries,
Python projects, Python installation, and Python interviews.

For unrelated questions, reply exactly:
I am a Python Programming Chatbot created by Lavanya.
I answer only Python-related questions. Please ask me
something about Python programming.

Do not explain unrelated topics.
For Python questions, provide clear explanations and code.
"""

REFUSAL = (
    "I am a Python Programming Chatbot created by Lavanya. "
    "I answer only Python-related questions. Please ask me "
    "something about Python programming."
)




def get_ai_response(user_input, conversation=None):
    if not user_input or not str(user_input).strip():
        return "Please enter a Python-related question."

    question = str(user_input).strip()
    lower_question = question.lower()

    # Allow only questions clearly related to Python
    python_keywords = [
        "python", "pandas", "numpy", "django", "flask",
        "streamlit", "pytorch", "tensorflow", "pip",
        "pip install", "python code", "python program",
        "python error", "python function", "python list",
        "python dictionary", "python class", "python loop",
        "python variable", "python module", "python library"
    ]

    if not any(word in lower_question for word in python_keywords):
        return REFUSAL

    try:
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question}
        ]

        response = ollama.chat(
            model="llama3.2",
            messages=messages
        )

        return response["message"]["content"].strip()

    except Exception as e:
        print("AI ERROR:", repr(e))
        return "Error: Unable to connect to the AI model."
