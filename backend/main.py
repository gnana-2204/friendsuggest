import json
import os
from functools import lru_cache

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from backend.algorithms.optimized import recommend_friends

# Create FastAPI application
app = FastAPI(
    title="FriendSuggest API",
    description="Optimized Two-Hop Friend Recommendation System",
    version="1.0"
)

# Allow frontend connections
FRONTEND_ORIGINS = os.getenv(
    "FRONTEND_ORIGINS",
    "http://localhost:3000,http://localhost:5173"
).split(",")

FRONTEND_ORIGINS = [
    origin.strip()
    for origin in FRONTEND_ORIGINS
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=FRONTEND_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

DATASET_FOLDER = os.path.join(
    os.path.dirname(__file__),
    "datasets"
)

DATASETS = {
    1000: "dataset_1000.json",
    10000: "dataset_10000.json",
    50000: "dataset_50000.json",
    100000: "dataset_100000.json",
    500000: "dataset_500000.json",
    1000000: "dataset_1000000.json"
}

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=1000)

@lru_cache(maxsize=1)
def load_graph(dataset_size):
    filename = DATASETS.get(dataset_size)

    if not filename:
        raise HTTPException(
            status_code=400,
            detail="Invalid dataset size"
        )

    path = os.path.join(DATASET_FOLDER, filename)

    if not os.path.isfile(path):
        raise HTTPException(
            status_code=404,
            detail=f"Dataset file not found: {filename}"
        )

    try:
        with open(path, "r", encoding="utf-8") as file:
            graph_data = json.load(file)

        graph = {
            str(user): set(map(str, friends))
            for user, friends in graph_data.items()
        }

        del graph_data

        return graph

    except json.JSONDecodeError:
        raise HTTPException(
            status_code=500,
            detail=f"Dataset file is invalid: {filename}"
        )


@app.get("/")
def home():
    return {
        "message": "Welcome to FriendSuggest API",
        "status": "Running"
    }


@app.get("/recommend/{user_id}")
def get_recommendations(user_id: str, dataset_size: int = 1000):
    graph = load_graph(dataset_size)

    if user_id not in graph:
        raise HTTPException(status_code=404, detail="User not found")

    # First-degree: direct connections
    first_degree = sorted(
    graph.get(user_id, set()),
    key=int
)

    # Second-degree: friends of friends
    recommendations = recommend_friends(graph, user_id)

    second_degree = [
        {
            "user_id": user,
            "degree": 2,
            "mutual_friends": count
        }
        for user, count in recommendations
    ]

    return {
        "user_id": user_id,
        "first_degree": [
            {
                "user_id": friend,
                "degree": 1
            }
            for friend in first_degree
        ],
        "second_degree": second_degree,
        "total_first_degree": len(first_degree),
        "total_recommendations": len(second_degree)
    }
@app.post("/chat")
def chat(request: ChatRequest):
    message = request.message.strip().lower()

    if not message:
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    if any(word in message for word in ["hello", "hi", "hey"]):
        reply = "Hello! Welcome to FriendSphere. What would you like to know?"

    elif "first degree" in message or "direct connection" in message:
        reply = "First-degree connections are users directly connected to your selected User ID."

    elif "second degree" in message or "friends of friends" in message:
        reply = "Second-degree connections are users connected through your direct friends. They are ranked using mutual-friend counts."

    elif "mutual" in message:
        reply = "Mutual friends are connections shared between you and another user. FriendSphere uses their count to rank recommendations."

    elif "algorithm" in message or "optimized" in message:
        reply = "FriendSphere uses an optimized two-hop recommendation approach. It explores direct friends and their connections, counts mutual friends, and ranks eligible recommendations."

    elif "dataset" in message or "users" in message:
        reply = "FriendSphere supports datasets containing 1,000, 10,000, 50,000, 100,000, 500,000 and 1,000,000 users."

    elif "third degree" in message:
        reply = "The current FriendSphere recommendation system focuses on first-degree and second-degree connections."

    elif "recommendation" in message:
        reply = "Enter your User ID, select a dataset and click Find Connections to view your direct connections and second-degree recommendations."

    else:
        reply = "I'm the FriendSphere project assistant. I can explain our recommendation algorithm, connections, mutual friends and datasets. What would you like to know?"

    return {"reply": reply}