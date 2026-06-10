from fastapi import FastAPI

from retriever import retrieve
from generator import generate_answer

app = FastAPI()


@app.get("/")
def home():

    return {"message": "RAG API Running"}


@app.post("/ask")
def ask(question: str):

    context = retrieve(question)

    answer = generate_answer(context)

    return {
        "question": question,
        "answer": answer
    }