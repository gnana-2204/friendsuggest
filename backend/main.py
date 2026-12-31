import csv
import json
import os
import re
import time
import tracemalloc

from difflib import SequenceMatcher
from functools import lru_cache
from statistics import mean
from typing import Literal

import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from backend.algorithms.naive import naive_friend_suggestions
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
    "http://localhost:3000,http://localhost:5173,http://127.0.0.1:5173,http://[::1]:5173,https://friendsuggest-frontend.vercel.app"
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
    500000: "dataset_500000.json"
}
BENCHMARK_FILE = os.path.join(
    os.path.dirname(__file__),
    "benchmark_comparison_results_corrected.csv"
)

class ChatMessage(BaseModel):
    role: Literal["user", "model"]
    text: str = Field(min_length=1, max_length=1000)


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=1000)
    language: str = "en"
    history: list[ChatMessage] = Field(default_factory=list, max_length=10)
class BenchmarkRequest(BaseModel):
    dataset_size: int
    user_id: str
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

@lru_cache(maxsize=1)
def load_benchmark_results():
    if not os.path.isfile(BENCHMARK_FILE):
        raise HTTPException(
            status_code=404,
            detail="Benchmark results file not found."
        )

    results = {}

    try:
        with open(
            BENCHMARK_FILE,
            "r",
            encoding="utf-8",
            newline=""
        ) as file:
            reader = csv.DictReader(file)

            for row in reader:
                dataset_size = int(row["dataset_users"])
                algorithm = row["algorithm"].lower()

                results.setdefault(dataset_size, {})

                results[dataset_size][algorithm] = {
                    "average_latency_ms": float(
                        row["average_latency_ms"]
                    ),
                    "average_users_examined": float(
                        row["average_users_examined"]
                    ),
                    "average_edges_examined": float(
                        row["average_edges_examined"]
                    ),
                    "peak_additional_memory_mb": float(
                        row["peak_additional_memory_mb"]
                    ),
                    "queries": int(row["queries"]),
                    "repetitions": int(row["repetitions"])
                }

        return results

    except (ValueError, KeyError, csv.Error) as error:
        raise HTTPException(
            status_code=500,
            detail=f"Invalid benchmark results file: {error}"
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
@app.get("/benchmark/{dataset_size}")
def get_benchmark_results(dataset_size: int):

    if dataset_size not in DATASETS:
        raise HTTPException(
            status_code=400,
            detail="Invalid dataset size."
        )

    results = load_benchmark_results()

    dataset_results = results.get(dataset_size)

    if not dataset_results:
        raise HTTPException(
            status_code=404,
            detail="Benchmark results not available for this dataset."
        )

    return {
        "dataset_users": dataset_size,
        "algorithms": dataset_results
    }
@app.post("/benchmark/run")
def run_live_benchmark(request: BenchmarkRequest):

    dataset_size = request.dataset_size
    user_id = str(request.user_id)

    if dataset_size not in DATASETS:
        raise HTTPException(
            status_code=400,
            detail="Invalid dataset size."
        )

    graph = load_graph(dataset_size)

    if user_id not in graph:
        raise HTTPException(
            status_code=404,
            detail=f"User ID {user_id} not found in this dataset."
        )

    # Run both algorithms and measure average execution time.
    def measure_time(function, repetitions=5):

        timings = []
        result = None

        for _ in range(repetitions):
            start = time.perf_counter()

            result = function(graph, user_id)

            end = time.perf_counter()

            timings.append((end - start) * 1000)

        return mean(timings), result

    naive_time, naive_result = measure_time(
        naive_friend_suggestions
    )

    optimized_time, optimized_result = measure_time(
        recommend_friends
    )

    # Normalize both outputs for correctness comparison.
    naive_normalized = [
        (item["user_id"], item["mutual_friends"])
        for item in naive_result
    ]

    optimized_normalized = [
        (user, count)
        for user, count in optimized_result
    ]

    results_match = naive_normalized == optimized_normalized

    # Measure additional traced memory separately.
    def measure_memory(function):

        tracemalloc.start()
        tracemalloc.reset_peak()

        function(graph, user_id)

        _, peak_memory = tracemalloc.get_traced_memory()

        tracemalloc.stop()

        return peak_memory / (1024 * 1024)

    naive_memory = measure_memory(naive_friend_suggestions)
    optimized_memory = measure_memory(recommend_friends)

    # Calculate graph-work counters.
    direct_friends = set(graph[user_id])

    naive_users_examined = len(graph) - 1

    naive_edges_examined = sum(
        len(graph[candidate])
        for candidate in graph
        if candidate != user_id
        and candidate not in direct_friends
    )

    expanded_nodes = {user_id} | direct_friends

    optimized_edges_examined = sum(
        len(graph.get(node, set()))
        for node in expanded_nodes
    )

    optimized_users_examined = len(
        expanded_nodes |
        {
            neighbor
            for node in expanded_nodes
            for neighbor in graph.get(node, set())
        }
    )

    speedup = (
        naive_time / optimized_time
        if optimized_time > 0
        else None
    )

    return {
        "dataset_users": dataset_size,
        "user_id": user_id,
        "repetitions": 5,
        "results_match": results_match,
        "recommendation_count": len(optimized_result),
        "speedup": round(speedup, 2) if speedup else None,

        "algorithms": {
            "naive": {
                "average_latency_ms": round(naive_time, 6),
                "users_examined": naive_users_examined,
                "edges_examined": naive_edges_examined,
                "peak_additional_memory_mb": round(
                    naive_memory, 6
                )
            },

            "optimized": {
                "average_latency_ms": round(optimized_time, 6),
                "users_examined": optimized_users_examined,
                "edges_examined": optimized_edges_examined,
                "peak_additional_memory_mb": round(
                    optimized_memory, 6
                )
            }
        }
    }
def offline_chat_reply(message: str) -> str:
    normalized = re.sub(r"[^a-z0-9]+", " ", message.casefold()).strip()
    words = normalized.split()

    def mentions(*terms: str) -> bool:
        for term in terms:
            if " " in term and term in normalized:
                return True
            if term in words:
                return True
            if len(term) >= 4 and any(
                len(word) >= 4
                and SequenceMatcher(None, word, term).ratio() >= 0.74
                for word in words
            ):
                return True
        return False

    if mentions("third degree", "third-degree"):
        answer = "FriendSuggest currently focuses on first- and second-degree connections, not third-degree recommendations."
    elif mentions("first degree", "first-degree", "direct connection", "direct friend"):
        answer = "First-degree connections are people directly linked to your selected User ID."
    elif mentions("second degree", "second-degree", "friends of friends"):
        answer = "Second-degree connections are friends of your direct friends, ranked by shared mutual friends."
    elif mentions("mutual", "common friends", "shared friends"):
        answer = "Mutual friends are people connected to both users. FriendSuggest counts them to rank second-degree recommendations."
    elif mentions("algorithm", "optimized", "bfs", "breadth"):
        answer = "FriendSuggest uses two-hop BFS: it explores your direct friends and their connections, then ranks eligible people by mutual-friend count."
    elif mentions("dataset", "users", "data size"):
        answer = "Available datasets contain 1,000, 10,000, 50,000, 100,000, or 500,000 users."
    elif mentions("recommend", "recommendation", "suggestion", "find connection"):
        answer = "Enter a User ID, choose a dataset, and select Find Connections to see direct connections and second-degree recommendations."
    elif mentions("hello", "hey", "hii", "hai", "hi"):
        answer = "Hi! Ask me about connections, mutual friends, recommendations, datasets, or how the BFS works."
    else:
        return (
            "I can help with FriendSuggest questions about recommendations, mutual friends, "
            "datasets, or BFS. What would you like to know?"
        )

    return answer


@app.post("/chat")
async def chat(request: ChatRequest):
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        return {"reply": offline_chat_reply(request.message)}

    language_names = {
        "en": "English",
        "te": "Telugu",
        "hi": "Hindi",
        "ta": "Tamil",
        "kn": "Kannada",
    }
    language = language_names.get(request.language.lower(), "English")
    conversation = [
        {"role": turn.role, "parts": [{"text": turn.text} ]}
        for turn in request.history[-10:]
    ]
    while conversation and conversation[0]["role"] == "model":
        conversation.pop(0)
    conversation.append({"role": "user", "parts": [{"text": request.message.strip()}]})

    payload = {
        "systemInstruction": {
            "parts": [{
                "text": (
                    "You are FriendSphere's helpful AI assistant. Answer general questions "
                    "naturally and accurately, as well as questions about FriendSuggest. "
                    "For app-specific facts, use this context: FriendSuggest recommends "
                    "second-degree connections by exploring a social graph with two-hop BFS, "
                    "counting mutual friends, and ranking candidates. It supports datasets "
                    "of 1,000, 10,000, 50,000, 100,000, and 500,000 users. Do not claim "
                    "you can see a user's private data or live recommendations. Be concise, "
                    "warm, and conversational, with occasional gentle humor that never gets "
                    f"in the way. Reply in {language}."
                )
            }]
        },
        "contents": conversation,
        "generationConfig": {
            "temperature": 0.75,
            "maxOutputTokens": 256,
        },
    }
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

    try:
        async with httpx.AsyncClient(timeout=20.0) as client:
            response = await client.post(
                url,
                headers={"x-goog-api-key": api_key},
                json=payload,
            )
    except httpx.TimeoutException as error:
        raise HTTPException(
            status_code=504,
            detail="The AI assistant took too long to reply. Please try again.",
        ) from error
    except httpx.HTTPError as error:
        raise HTTPException(
            status_code=502,
            detail="Could not reach the AI service. Please try again shortly.",
        ) from error

    if response.status_code == 429:
        raise HTTPException(
            status_code=503,
            detail="The AI assistant is busy. Please try again in a moment.",
        )
    if not response.is_success:
        raise HTTPException(
            status_code=502,
            detail="The AI service could not complete that reply. Please try again.",
        )

    try:
        parts = response.json()["candidates"][0]["content"]["parts"]
        reply = "".join(part.get("text", "") for part in parts).strip()
    except (KeyError, IndexError, TypeError, ValueError) as error:
        raise HTTPException(
            status_code=502,
            detail="The AI service returned an empty or invalid reply. Please try again.",
        ) from error

    if not reply:
        raise HTTPException(
            status_code=502,
            detail="The AI service returned an empty reply. Please try again.",
        )

    return {"reply": reply}