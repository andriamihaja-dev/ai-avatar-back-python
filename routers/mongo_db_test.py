# from fastapi import APIRouter, HTTPException
# from pymongo import MongoClient
# from dotenv import load_dotenv
# from pydantic import BaseModel, Field
# import os

# load_dotenv()
# # routers/mongo_db_test.py
# router = APIRouter()

# # MongoDB connection setup
# MONGO_URI = os.getenv("MONGODB_URI")
# client = MongoClient(MONGO_URI)
# db = client["animedb"]  # Use your actual database name
# collection = db["movies"]  # Use your actual collection name

# # Define a Pydantic model for the document
# class DocumentModel(BaseModel):
#     text: str = Field(..., example="Hello, this is a test document.")

# @router.get("/mongo-test")
# def mongo_test():
#     try:
#         # Ping MongoDB to check connection
#         client.admin.command('ping')
#         return {"message": "Ping successful! Connected to MongoDB."}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"MongoDB connection failed: {str(e)}")
    
# @router.post("/mongo-test/insert")
# def insert_document(document: DocumentModel):
#     try:
#         doc_dict = document.dict()
#         result = collection.insert_one(doc_dict)
#         return {"message": "Document inserted successfully", "id": str(result.inserted_id)}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Failed to insert document: {str(e)}")
    
# @router.delete("/movies/delete-all")
# def delete_all_movies():
#     deleted = collection.delete_many({})
#     return {"message": f"{deleted.deleted_count} documents deleted"}
