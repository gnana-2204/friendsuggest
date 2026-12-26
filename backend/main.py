import json
import os

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from backend.algorithms.optimized import recommend_friends

# Create FastAPI application
app = FastAPI(
    title="FriendSuggest API",
    description="Optimized Two-Hop Friend Recommendation System",
    version="1.0"
)

# Allow frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Load friendship dataset
DATASET_PATH = os.path.join(
    os.path.dirname(__file__),
    "datasets",
    "dataset_1000.json"
)

with open(DATASET_PATH, "r") as file:
    graph_data = json.load(file)

graph = {
    user: set(friends)
    for user, friends in graph_data.items()
}


@app.get("/")
def home():
    return {
        "message": "Welcome to FriendSuggest API",
        "status": "Running"
    }


@app.get("/recommend/{user_id}")
def get_recommendations(user_id: str):

    if user_id not in graph:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    recommendations = recommend_friends(graph, user_id)

    return {
        "user_id": user_id,
        "total_recommendations": len(recommendations),
        "recommendations": [
            {
                "user_id": user,
                "mutual_friends": count
            }
            for user, count in recommendations
        ]
    }