FriendSuggest

An Optimized Two-Hop Friend Recommendation System

FriendSuggest is a graph-based friend recommendation application that suggests potential friends based on mutual connections in a social network.

The project compares a Naive Algorithm with an Optimized Queue-Based Breadth-First Search (BFS) Algorithm to demonstrate how algorithm design can improve recommendation efficiency.

Features

- Recommends friends based on mutual connections.
- Uses an undirected graph to represent friendships.
- Implements both Naive and Optimized recommendation algorithms.
- Limits optimized BFS traversal to exactly two hops.
- Ranks recommendations by mutual-friend count.
- Uses numeric user ID as the tie-breaker.
- Provides a FastAPI backend and React frontend.
- Supports multiple network dataset sizes.

How the Recommendation Works

The system considers a social network in which:

- Users represent vertices (nodes).
- Friendships represent edges.
- Friend recommendations are based on second-degree connections.

For a selected user:

1. Identify their direct friends (first-degree connections).
2. Explore the friends of those direct friends (second-degree connections).
3. Exclude the selected user and their existing direct friends.
4. Count how many direct friends each candidate shares with the selected user.
5. Rank candidates by:
   - Mutual friends in descending order.
   - Numeric user ID in ascending order when counts are equal.

Optimized Algorithm

The optimized implementation uses a genuine queue-based BFS traversal.

It starts at depth 0, explores direct friends at depth 1, and discovers potential recommendations at depth 2. Nodes at depth 2 are not expanded further.

Technology Stack

Component| Technology
Programming Language| Python
Backend| FastAPI
Frontend| React
Frontend Build Tool| Vite
Graph Representation| Adjacency Sets
Dataset Format| JSON
Testing| Pytest
Server| Uvicorn

Project Structure

friendsuggest/
│
├── backend/
│   ├── algorithms/
│   │   ├── naive.py
│   │   └── optimized.py
│   │
│   ├── app/
│   │   └── graph.py
│   │
│   ├── datasets/
│   │   ├── dataset_1000.json
│   │   ├── dataset_10000.json
│   │   ├── dataset_50000.json
│   │   ├── dataset_100000.json
│   │   ├── dataset_500000.json
│   │   └── dataset_1000000.json
│   │
│   ├── main.py
│   ├── compare_correctness.py
│   └── compare_benchmark.py
│
├── frontend/
│   └── src/
│
├── tests/
│   └── test_graph.py
│
├── requirements.txt
├── README.md
├── CONTRACT.md
├── .gitignore
└── .gitattributes

Datasets

The project includes six social network datasets.

Users| Friendships
1,000| 3,000
10,000| 30,000
50,000| 200,000
100,000| 500,000
500,000| 2,000,000
1,000,000| 5,000,000

The first five datasets correspond to the original project requirements. The 1-million-user dataset is an additional scalability extension.

Installation and Setup

1. Clone the repository

git clone https://github.com/gnana-2204/friendsuggest.git
cd friendsuggest

2. Set up the Python environment

python -m venv venv

Activate it on Windows:

.\venv\Scripts\Activate.ps1

3. Install backend dependencies

pip install -r requirements.txt

4. Start the backend

uvicorn backend.main:app --reload

The FastAPI server will be available at:

"http://127.0.0.1:8000"

API documentation:

"http://127.0.0.1:8000/docs"

5. Start the frontend

Open a second terminal:

cd frontend
npm install
npm run dev

Open the local URL displayed by Vite in your terminal.

API Endpoints

Method| Endpoint| Purpose
GET| "/"| Check backend status
GET| "/recommend/{user_id}"| Retrieve friend recommendations
POST| "/chat"| Interact with the application's chat endpoint

The recommendation endpoint accepts a dataset size parameter.

Example:

/recommend/10?dataset_size=1000

Testing and Benchmarking

The project includes tools to evaluate algorithm correctness and performance.

Correctness comparison

python -m backend.compare_correctness

This compares Naive and Optimized algorithm results across the datasets.

Benchmark comparison

python -m backend.compare_benchmark

This measures and compares algorithm performance, including execution time, memory usage, and work-related counters.

Run tests

python -m pytest

Project Objective

The main objective of FriendSuggest is to demonstrate how an optimized graph traversal algorithm can improve the efficiency of friend recommendations while maintaining correctness.

By comparing the Naive approach with a two-hop BFS implementation, the project explores algorithm efficiency, scalability, and practical graph-based applications.