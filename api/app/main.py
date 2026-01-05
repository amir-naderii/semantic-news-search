from fastapi import FastAPI, HTTPException
from mangum import Mangum
from app.model import model_service
from app.database import search_similar_stories
from pydantic import BaseModel
from typing import List

app = FastAPI()

class BatchVectorizeRequest(BaseModel):
    texts: List[str]


@app.post("/vectorize_batch")
def create_embedding_endpoint(payload: BatchVectorizeRequest):
    try:
        vectors = model_service.generate_embedding(payload.texts)
        return {"vectors": vectors}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/search")
def semantic_search(query: str):
    query_vector = model_service.generate_embedding([query])[0]
    results = search_similar_stories(query_vector, limit=5)
    
    return {
        "query": query,
        "matches": results
    }

