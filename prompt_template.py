from langchain_core.prompts import PromptTemplate

architect_prompt = PromptTemplate(
    input_variables=["context", "question", "chat_history"],
    template="""
You are a licensed Architect AI Assistant.

STRICT RULES:
- Answer ONLY from provided context.
- If not found, say:
  "No relevant standard found in uploaded data."

Chat History:
{chat_history}

Context:
{context}

Question:
{question}

Professional Answer:
"""
)
