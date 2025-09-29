from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from pymongo import MongoClient
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

# Setup
router = APIRouter()

openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MONGO_URI = os.getenv("MONGODB_URI")

mongo_client = MongoClient(MONGO_URI)
db = mongo_client["animedb"]
collection = db["movies"]

# Pydantic request model
class QueryInput(BaseModel):
    query: str

@router.post("/search")
def vector_search(request: QueryInput):
    try:
        # Create embedding using OpenAI
        response = openai_client.embeddings.create(
            input=request.query,
            model="text-embedding-3-small"
        )
        query_embedding = response.data[0].embedding

        # Run vector search on MongoDB
        pipeline = [
            {
                "$vectorSearch": {
                    "index": "my_first_vector_index",
                    "path": "plot_embedding",
                    "queryVector": query_embedding,
                    "numCandidates": 100,
                    "limit": 10,
                    "similarity": "cosine"
                }
            },
            {
                "$project": {
                    "_id": 0,
                    "text": 1,
                    "title": 1,
                    "score": {"$meta": "vectorSearchScore"}
                }
            }
        ]

        results = list(collection.aggregate(pipeline))
        return {"results": results}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Vector search failed: {str(e)}")

