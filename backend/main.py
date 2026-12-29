import csv
import json
import os
import time
import tracemalloc

from functools import lru_cache
from statistics import mean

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

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=1000)
    language: str = "en"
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
@app.post("/chat")
def chat(request: ChatRequest):
    message = request.message.strip().lower()
    language = request.language.lower()

    if not message:
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    if language not in ["en", "te", "hi", "ta", "kn"]:
        language = "en"

    responses = {
        "greeting": {
            "en": "Hello! Welcome to FriendSphere. What would you like to know?",
            "te": "హలో! FriendSphere కు స్వాగతం. మీరు ఏమి తెలుసుకోవాలనుకుంటున్నారు?",
            "hi": "नमस्ते! FriendSphere में आपका स्वागत है। आप क्या जानना चाहते हैं?",
            "ta": "வணக்கம்! FriendSphere-க்கு வரவேற்கிறோம். நீங்கள் என்ன தெரிந்துகொள்ள விரும்புகிறீர்கள்?",
            "kn": "ನಮಸ್ಕಾರ! FriendSphere ಗೆ ಸ್ವಾಗತ. ನೀವು ಏನು ತಿಳಿದುಕೊಳ್ಳಲು ಬಯಸುತ್ತೀರಿ?"
        },
        "first_degree": {
            "en": "First-degree connections are users directly connected to your selected User ID.",
            "te": "మొదటి స్థాయి కనెక్షన్లు అంటే మీరు ఎంచుకున్న User ID కు నేరుగా కనెక్ట్ అయిన వినియోగదారులు.",
            "hi": "प्रथम-स्तर के कनेक्शन वे उपयोगकर्ता हैं जो आपके चुने हुए User ID से सीधे जुड़े हैं।",
            "ta": "முதல் நிலை இணைப்புகள் என்பது நீங்கள் தேர்ந்தெடுத்த User ID-உடன் நேரடியாக இணைக்கப்பட்ட பயனர்கள்.",
            "kn": "ಮೊದಲ ಹಂತದ ಸಂಪರ್ಕಗಳು ಎಂದರೆ ನೀವು ಆಯ್ಕೆ ಮಾಡಿದ User ID ಗೆ ನೇರವಾಗಿ ಸಂಪರ್ಕ ಹೊಂದಿರುವ ಬಳಕೆದಾರರು."
        },
        "second_degree": {
            "en": "Second-degree connections are friends of your direct friends. They are ranked using mutual-friend counts.",
            "te": "రెండవ స్థాయి కనెక్షన్లు అంటే మీ ప్రత్యక్ష స్నేహితుల స్నేహితులు. పరస్పర స్నేహితుల సంఖ్య ఆధారంగా వీటిని ర్యాంక్ చేస్తాము.",
            "hi": "द्वितीय-स्तर के कनेक्शन आपके सीधे दोस्तों के दोस्त होते हैं। इन्हें आपसी दोस्तों की संख्या के आधार पर क्रम दिया जाता है।",
            "ta": "இரண்டாம் நிலை இணைப்புகள் உங்கள் நேரடி நண்பர்களின் நண்பர்கள். பொதுவான நண்பர்களின் எண்ணிக்கையின் அடிப்படையில் இவை வரிசைப்படுத்தப்படுகின்றன.",
            "kn": "ಎರಡನೇ ಹಂತದ ಸಂಪರ್ಕಗಳು ನಿಮ್ಮ ನೇರ ಸ್ನೇಹಿತರ ಸ್ನೇಹಿತರು. ಸಾಮಾನ್ಯ ಸ್ನೇಹಿತರ ಸಂಖ್ಯೆಯ ಆಧಾರದ ಮೇಲೆ ಇವುಗಳನ್ನು ಕ್ರಮಗೊಳಿಸಲಾಗುತ್ತದೆ."
        },
        "mutual": {
            "en": "Mutual friends are connections shared between you and another user. FriendSuggest uses their count to rank recommendations.",
            "te": "మ్యూచువల్ ఫ్రెండ్స్ అంటే మీకు మరియు మరొక వినియోగదారుకు ఉమ్మడిగా ఉన్న స్నేహితులు. సిఫార్సులను ర్యాంక్ చేయడానికి FriendSuggest వారి సంఖ్యను ఉపయోగిస్తుంది.",
            "hi": "म्यूचुअल फ्रेंड्स वे दोस्त हैं जो आपके और किसी दूसरे उपयोगकर्ता के बीच साझा होते हैं। FriendSuggest उनकी संख्या से सुझावों की रैंकिंग करता है।",
            "ta": "பொதுவான நண்பர்கள் என்பது உங்களுக்கும் மற்றொரு பயனருக்கும் பொதுவாக இருக்கும் நண்பர்கள். FriendSuggest அவர்களின் எண்ணிக்கையைப் பயன்படுத்தி பரிந்துரைகளை வரிசைப்படுத்துகிறது.",
            "kn": "ಪರಸ್ಪರ ಸ್ನೇಹಿತರು ಎಂದರೆ ನಿಮಗೂ ಮತ್ತೊಬ್ಬ ಬಳಕೆದಾರರಿಗೂ ಸಾಮಾನ್ಯವಾಗಿರುವ ಸ್ನೇಹಿತರು. FriendSuggest ಅವರ ಸಂಖ್ಯೆಯನ್ನು ಬಳಸಿ ಶಿಫಾರಸುಗಳನ್ನು ಕ್ರಮಗೊಳಿಸುತ್ತದೆ."
        },
        "algorithm": {
            "en": "FriendSuggest uses an optimized two-hop BFS approach. It explores direct friends and their connections, counts mutual friends, and ranks eligible recommendations.",
            "te": "FriendSuggest ఆప్టిమైజ్ చేసిన రెండు-దశల BFS పద్ధతిని ఉపయోగిస్తుంది. ఇది ప్రత్యక్ష స్నేహితులు మరియు వారి కనెక్షన్లను పరిశీలించి, మ్యూచువల్ స్నేహితుల సంఖ్యను లెక్కించి సిఫార్సులను ర్యాంక్ చేస్తుంది.",
            "hi": "FriendSuggest एक अनुकूलित two-hop BFS विधि का उपयोग करता है। यह सीधे दोस्तों और उनके कनेक्शन को देखता है, आपसी दोस्तों की संख्या गिनता है और सुझावों को क्रम देता है।",
            "ta": "FriendSuggest மேம்படுத்தப்பட்ட two-hop BFS முறையைப் பயன்படுத்துகிறது. இது நேரடி நண்பர்களையும் அவர்களின் இணைப்புகளையும் ஆய்வு செய்து, பொதுவான நண்பர்களைக் கணக்கிட்டு பரிந்துரைகளை வரிசைப்படுத்துகிறது.",
            "kn": "FriendSuggest ಸುಧಾರಿತ two-hop BFS ವಿಧಾನವನ್ನು ಬಳಸುತ್ತದೆ. ಇದು ನೇರ ಸ್ನೇಹಿತರ ಮತ್ತು ಅವರ ಸಂಪರ್ಕಗಳನ್ನು ಪರಿಶೀಲಿಸಿ, ಸಾಮಾನ್ಯ ಸ್ನೇಹಿತರ ಸಂಖ್ಯೆಯನ್ನು ಎಣಿಸಿ ಶಿಫಾರಸುಗಳನ್ನು ಕ್ರಮಗೊಳಿಸುತ್ತದೆ."
        },
        "dataset": {
            "en": "FriendSuggest supports datasets containing 1,000, 10,000, 50,000, 100,000 and 500,000 users.",
            "te": "FriendSuggest లో 1,000, 10,000, 50,000, 100,000 మరియు 500,000 వినియోగదారుల డేటాసెట్‌లు అందుబాటులో ఉన్నాయి.",
            "hi": "FriendSuggest में 1,000, 10,000, 50,000, 100,000 और 500,000 उपयोगकर्ताओं वाले डेटासेट उपलब्ध हैं।",
            "ta": "FriendSuggest-ல் 1,000, 10,000, 50,000, 100,000 மற்றும் 500,000 பயனர்களைக் கொண்ட தரவுத்தொகுப்புகள் உள்ளன.",
            "kn": "FriendSuggest ನಲ್ಲಿ 1,000, 10,000, 50,000, 100,000 ಮತ್ತು 500,000 ಬಳಕೆದಾರರನ್ನು ಹೊಂದಿರುವ ಡೇಟಾಸೆಟ್‌ಗಳಿವೆ."
        },
        "third_degree": {
            "en": "The current FriendSuggest recommendation system focuses on first-degree and second-degree connections.",
            "te": "ప్రస్తుత FriendSuggest సిఫార్సు వ్యవస్థ మొదటి మరియు రెండవ స్థాయి కనెక్షన్లపై దృష్టి పెడుతుంది.",
            "hi": "वर्तमान FriendSuggest सुझाव प्रणाली प्रथम और द्वितीय स्तर के कनेक्शन पर केंद्रित है।",
            "ta": "தற்போதைய FriendSuggest பரிந்துரை அமைப்பு முதல் மற்றும் இரண்டாம் நிலை இணைப்புகளில் கவனம் செலுத்துகிறது.",
            "kn": "ಪ್ರಸ್ತುತ FriendSuggest ಶಿಫಾರಸು ವ್ಯವಸ್ಥೆಯು ಮೊದಲ ಮತ್ತು ಎರಡನೇ ಹಂತದ ಸಂಪರ್ಕಗಳ ಮೇಲೆ ಗಮನಹರಿಸುತ್ತದೆ."
        },
        "recommendation": {
            "en": "Enter your User ID, select a dataset and click Find Connections to view your direct connections and second-degree recommendations.",
            "te": "మీ User ID నమోదు చేసి, డేటాసెట్ ఎంచుకుని Find Connections క్లిక్ చేయండి. మీ ప్రత్యక్ష కనెక్షన్లు మరియు రెండవ స్థాయి సిఫార్సులు కనిపిస్తాయి.",
            "hi": "अपना User ID दर्ज करें, डेटासेट चुनें और Find Connections पर क्लिक करें। आपको सीधे कनेक्शन और द्वितीय-स्तर के सुझाव दिखाई देंगे।",
            "ta": "உங்கள் User ID-ஐ உள்ளிட்டு, தரவுத்தொகுப்பைத் தேர்ந்தெடுத்து Find Connections-ஐ அழுத்தவும். உங்கள் நேரடி இணைப்புகளும் இரண்டாம் நிலை பரிந்துரைகளும் காட்டப்படும்.",
            "kn": "ನಿಮ್ಮ User ID ನಮೂದಿಸಿ, ಡೇಟಾಸೆಟ್ ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು Find Connections ಕ್ಲಿಕ್ ಮಾಡಿ. ನಿಮ್ಮ ನೇರ ಸಂಪರ್ಕಗಳು ಮತ್ತು ಎರಡನೇ ಹಂತದ ಶಿಫಾರಸುಗಳು ಕಾಣಿಸುತ್ತವೆ."
        },
        "fallback": {
            "en": "I'm the FriendSuggest assistant. I can explain recommendations, the BFS algorithm, mutual friends, connections and datasets. Try asking me about one of these topics.",
            "te": "నేను FriendSuggest సహాయకుడిని. సిఫార్సులు, BFS అల్గారిథమ్, మ్యూచువల్ ఫ్రెండ్స్, కనెక్షన్లు మరియు డేటాసెట్‌ల గురించి వివరించగలను. వీటిలో ఒక అంశం గురించి అడగండి.",
            "hi": "मैं FriendSuggest सहायक हूँ। मैं सुझावों, BFS एल्गोरिदम, आपसी दोस्तों, कनेक्शन और डेटासेट के बारे में बता सकता हूँ। इनमें से किसी विषय पर पूछें।",
            "ta": "நான் FriendSuggest உதவியாளர். பரிந்துரைகள், BFS அல்காரிதம், பொதுவான நண்பர்கள், இணைப்புகள் மற்றும் தரவுத்தொகுப்புகள் பற்றி விளக்க முடியும். இவற்றில் ஒன்றைப் பற்றி கேளுங்கள்.",
            "kn": "ನಾನು FriendSuggest ಸಹಾಯಕ. ಶಿಫಾರಸುಗಳು, BFS ಅಲ್ಗಾರಿದಮ್, ಪರಸ್ಪರ ಸ್ನೇಹಿತರು, ಸಂಪರ್ಕಗಳು ಮತ್ತು ಡೇಟಾಸೆಟ್‌ಗಳ ಬಗ್ಗೆ ವಿವರಿಸಬಲ್ಲೆ. ಇವುಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ವಿಷಯದ ಬಗ್ಗೆ ಕೇಳಿ."
        }
    }

    words = set(message.split())

    if words.intersection({"hello", "hi", "hey", "hii", "hai"}):
        intent = "greeting"
    elif "third degree" in message or "third-degree" in message:
        intent = "third_degree"
    elif (
        "first degree" in message
        or "first-degree" in message
        or "direct connection" in message
    ):
        intent = "first_degree"
    elif (
        "second degree" in message
        or "second-degree" in message
        or "friends of friends" in message
    ):
        intent = "second_degree"
    elif "mutual" in message:
        intent = "mutual"
    elif "algorithm" in message or "optimized" in message or "bfs" in words:
        intent = "algorithm"
    elif "dataset" in message or "users" in words:
        intent = "dataset"
    elif "recommendation" in message or "recommend" in words:
        intent = "recommendation"
    else:
        intent = "fallback"

    return {"reply": responses[intent][language]}