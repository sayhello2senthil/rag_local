import requests

#Local Models

deepseek = "deepseek-r1:1.5b"
qwen = "qwen2.5-coder:1.5b"

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = deepseek

def ask_llm(question, context):

    prompt = f"""
You are answering questions using the provided context.

If the answer is not in the context, say "I don't know".

Context:
{context}

Question:
{question}

Answer:
"""
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "think":False,
        "options": {
        "temperature": 0.3        
    }

    }

    r = requests.post(OLLAMA_URL, json=payload)
    data = r.json()

    return data["response"]

