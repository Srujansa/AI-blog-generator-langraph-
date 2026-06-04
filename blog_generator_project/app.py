from fastapi import FastAPI
from pydantic import BaseModel

from src.llms.groqllm import GroqLLM
from src.graphs.graph_builder import GraphBuilder

app = FastAPI()

class BlogRequest(BaseModel):
    topic: str

@app.post("/blog")
async def generate_blog(req: BlogRequest):
    llm = GroqLLM().get_llm()
    graph = GraphBuilder(llm).build()

    result = graph.invoke({
        "topic": req.topic
    })

    return result
