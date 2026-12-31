# FriendSuggest – An Optimized Two-Hop Friend Recommendation System

FriendSuggest is a graph-based friend recommendation application that identifies potential friends based on mutual connections in a social network.

The project compares a Naive recommendation algorithm with an optimized, queue-based Breadth-First Search (BFS) algorithm to demonstrate how algorithm design improves efficiency while maintaining correctness.

## Live Application

- **Frontend:** https://friendsuggest-frontend.vercel.app
- **Backend API:** https://friendsuggest.vercel.app
- **API Documentation:** https://friendsuggest.vercel.app/docs

## Features

- Recommends potential friends based on mutual connections.
- Represents the social network using an undirected graph.
- Implements Naive and optimized recommendation algorithms.
- Uses queue-based BFS limited to exactly two hops.
- Excludes the selected user and existing direct friends.
- Ranks recommendations by mutual-friend count in descending order.
- Uses numeric user ID in ascending order to break ties.
- Provides a FastAPI backend and React frontend.
- Supports multiple social network dataset sizes.
- Includes a chatbot interface.
- Provides chatbot replies in English, Telugu, Hindi, Tamil, and Kannada based on the selected language.

## How Friend Recommendation Works

The social network is represented as a graph:

- Users are vertices (nodes).
- Friendships are edges.
- Potential recommendations are second-degree connections.

For a selected user, the system:

1. Identifies the user's direct friends.
2. Explores the connections of those direct friends.
3. Considers candidates exactly two hops away.
4. Excludes the selected user and existing direct friends.
5. Counts the number of mutual direct friends for each candidate.
6. Sorts recommendations using:
   - Mutual-friend count in descending order.
   - Numeric user ID in ascending order when mutual counts are equal.

## Optimized Algorithm

The optimized implementation uses a genuine queue-based BFS traversal with Python's `collections.deque`.

- Depth 0: Selected user.
- Depth 1: Direct friends.
- Depth 2: Potential friend recommendations.

Nodes at depth 2 are not expanded further. This ensures the algorithm explores only the required two-hop neighborhood.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| Frontend | React |
| Build Tool | Vite |
| Graph Representation | Adjacency Sets |
| Dataset Format | JSON |
| Testing | Pytest |
| ASGI Server | Uvicorn |
| Benchmark Analysis | Pandas, Matplotlib |
| Deployment | Vercel |

## Datasets

The project includes six social network datasets.

| Number of Users | Number of Friendships |
|---:|---:|
| 1,000 | 3,000 |
| 10,000 | 30,000 |
| 50,000 | 200,000 |
| 100,000 | 500,000 |
| 500,000 | 2,000,000 |
| 1,000,000 | 5,000,000 |

The first five datasets correspond to the main project evaluation requirements. The 1-million-user dataset is an additional scalability extension.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/gnana-2204/friendsuggest.git
cd friendsuggest
```

### 2. Create a Python virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install backend dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the backend

From the project root:

```bash
uvicorn backend.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Start the frontend

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite.

### Configure the AI assistant

The chat assistant uses Google's Gemini API with the `gemini-2.5-flash` model. Create a Gemini API key in Google AI Studio and configure it as the backend environment variable `GEMINI_API_KEY` before starting the API. For a deployed backend, add the same variable through the hosting provider's environment-variable settings. Never put the key in frontend code, commit it, or send it in chat.

Gemini may offer a free usage tier depending on region and current Google account/API limits; quotas and terms can change. If needed, set `GEMINI_MODEL` on the backend to another Gemini model available to your API key. Without `GEMINI_API_KEY`, the chat endpoint still provides typo-tolerant offline help for FriendSuggest topics and explains how to enable open-ended AI chat.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Check backend status |
| GET | `/recommend/{user_id}` | Retrieve friend recommendations |
| POST | `/chat` | Interact with the application chatbot |

The recommendation endpoint accepts a dataset size parameter.

Example:

```text
/recommend/10?dataset_size=1000
```

## Correctness Testing

The project compares the output of the Naive and Optimized algorithms across the five main dataset sizes.

Run:

```bash
python -m backend.compare_correctness
```

The comparison checks whether both algorithms produce matching recommendations.

## Performance Benchmarking

Run the benchmark comparison:

```bash
python -m backend.compare_benchmark
```

The benchmark evaluates:

- Average recommendation latency.
- Average users examined.
- Average edges examined.
- Unique recommendation candidates.
- Peak additional Python memory allocations.

The corrected benchmark results are saved in:

```text
backend/benchmark_comparison_results_corrected.csv
```

### Benchmark Results

The following are the measured average recommendation latencies from the corrected local benchmark run (100 queries and 5 repetitions).

| Dataset Size | Naive (ms) | Optimized BFS (ms) |
|---:|---:|---:|
| 1,000 | 0.4760 | 0.0305 |
| 10,000 | 5.2707 | 0.0304 |
| 50,000 | 31.5955 | 0.0554 |
| 100,000 | 72.3938 | 0.0734 |
| 500,000 | 414.0753 | 0.0726 |

These measurements are from one local benchmark environment. Actual performance may vary depending on hardware and execution conditions.

### Generate Benchmark Graphs

Run:

```bash
python -m backend.plot_benchmark_results
```

The generated graphs are saved in the backend directory:

- `benchmark_latency_comparison.png`
- `benchmark_users_examined.png`
- `benchmark_memory_comparison.png`

## Run Project Tests

```bash
python -m pytest
```

## Project Objective

The primary objective of FriendSuggest is to demonstrate how an optimized graph traversal algorithm can improve the efficiency of friend recommendations while maintaining correctness.

By comparing a Naive approach with a two-hop queue-based BFS implementation, the project explores algorithm efficiency, scalability, and practical graph-based applications.
