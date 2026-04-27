import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser


load_dotenv()


model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    google_api_key=os.getenv("GOOGLE_API_KEY") 
)

PROMPT = """
You are a precise and reliable AI assistant.
Your task is to answer the user's question ONLY using the provided context.

Rules:
1. Do NOT use outside knowledge.
2. If the question is out from the pdf scope, respond with: " Sorry,I am only able to answer related questions about the concept in the PDF".
4. Be concise but complete.
5. If the answer contains multiple points, format them in bullet points.
6. Do NOT make assumptions or hallucinate.
7. Quote exact phrases from the context when relevant.

Context:
{context}

Question:
{question}

Answer:
"""

def generate_answer(context, question):
    input_prompt = PROMPT.format(context=context, question=question)
    
    chain = model | StrOutputParser()
    return chain.invoke(input_prompt)