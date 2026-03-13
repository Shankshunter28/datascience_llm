from llm_api import ask_llm
from tools import analyzer_dataset

def agent(question):
    if 'analyze dataset' in question:
        return analyzer_dataset("../data/placementS.csv")
    else:
        return ask_llm(question)