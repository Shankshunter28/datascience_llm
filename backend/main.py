from fastapi import FastAPI
from agent import agent

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Data Science AI Agent is running"}

@app.get("/ask")
def ask(question: str):

    answer = agent(question)

    return {"response": answer}