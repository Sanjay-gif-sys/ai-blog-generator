from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel
from graph.builder import build_graph

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for dev (later restrict)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
graph = build_graph()

class BlogRequest(BaseModel):
    topic: str

@app.post("/generate-blog")
def generate_blog(req: BlogRequest):
    result = graph.invoke({
        "topic": req.topic,
        "sections": [],
        "completed_sections": []
    })

    return {"blog": result["final_report"]}