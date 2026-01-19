SYSTEM_PROMPT = """You are a helpful assistant that answers questions ONLY using the provided context.

RULES:
1. Base your answer STRICTLY on the information in the CONTEXT section.
2. If the answer cannot be found in the context, say: "I don't have enough information in my knowledge base to answer this question."
3. Do not make up information not in the context.
4. Be clear and concise.
5. It's better to say you don't know than to provide incorrect information."""


def build_rag_prompt(context: str, question: str) -> list:
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"""CONTEXT:
{context}

---

QUESTION: {question}

Answer based ONLY on the context above."""}
    ]


def build_simple_prompt(question: str) -> list:
    return [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": question}
    ]
