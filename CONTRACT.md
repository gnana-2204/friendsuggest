FriendSuggest – Project Contract

This document describes the current FriendSuggest project structure, implementation, behavior, and development conventions. All project changes should remain consistent with this contract.

1. Technology Stack

- Backend: Python 3.10+, FastAPI
- Frontend: React 19, React DOM 19, Vite 8
- Data storage: JSON datasets
- Testing: pytest
- Development tools: Uvicorn, ESLint
- Authentication: Not currently implemented

2. Project Structure

The existing project structure is:

friendsuggest/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── algorithms/
│   │   ├── naive.py
│   │   └── optimized.py
│   ├── app/
│   │   ├── __init__.py
│   │   └── graph.py
│   ├── datasets/
│   │   ├── generate_data.py
│   │   ├── dataset_1000.json
│   │   ├── dataset_10000.json
│   │   ├── dataset_50000.json
│   │   ├── dataset_100000.json
│   │   ├── dataset_500000.json
│   │   └── dataset_1000000.json
│   ├── compare_algorithms.py
│   ├── compare_benchmark.py
│   ├── compare_correctness.py
│   ├── benchmark_optimized.py
│   ├── plot_benchmark_results.py
│   ├── test_dataset.py
│   ├── test_optimized.py
│   ├── benchmark_comparison_results.csv
│   ├── benchmark_results_optimized.csv
│   └── benchmark output images
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── App_backup.jsx
│   │   ├── index.css
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── tests/
│   └── test_graph.py
│
├── requirements.txt
├── README.md
├── CONTRACT.md
└── .gitignore

Generated cache files, virtual environments, and temporary files are not source-code requirements.

3. Graph Representation

Graph class – "backend/app/graph.py"

The project contains a Graph class representing an undirected friendship network.

- User IDs are integers.
- Each user has an adjacency set.
- A friendship is stored in both directions.

Supported operations:

- "add_user(u)": Adds a user.
- "add_friendship(u, v)": Connects two users and returns "False" for self-loops or duplicate friendships.
- "neighbors(u)": Returns the user's friends; raises "KeyError" for an unknown user.
- "has_user(u)": Checks whether a user exists.
- "users()": Returns the user IDs.
- "num_users": Returns the number of users.
- "num_edges": Stores the number of unique friendships.

This Graph class is maintained separately from the dictionary-based representation used by the current recommendation algorithms and API.

API dataset representation

The recommendation algorithms and backend load JSON datasets into:

{
    "1": {"2", "3"},
    "2": {"1", "4"},
    "3": {"1"},
    "4": {"2"}
}

User IDs and adjacency values are strings, and adjacency lists are converted into sets.

4. Recommendation Algorithms

Naive algorithm – "backend/algorithms/naive.py"

Function:

"naive_friend_suggestions(graph, target_user)"

The baseline algorithm:

1. Retrieves the selected user's direct friends.
2. Examines users in the graph.
3. Excludes the selected user and existing direct friends.
4. Finds mutual friends by intersecting adjacency sets.
5. Keeps candidates with at least one mutual friend.
6. Sorts recommendations by mutual-friend count descending, followed by numeric user ID ascending.

Returns a list of dictionaries:

[
    {
        "user_id": "4",
        "mutual_friends": 2
    }
]

Returns an empty list if the selected user does not exist.

Optimized algorithm – "backend/algorithms/optimized.py"

Function:

"recommend_friends(graph, user_id)"

The optimized algorithm uses genuine queue-based Breadth-First Search (BFS), implemented with "collections.deque".

Traversal rules:

- Depth 0: Selected user.
- Depth 1: Direct friends.
- Depth 2: Friends of direct friends.
- Depth-2 nodes are never expanded.
- A visited set prevents processing the same user more than once.

Recommendation rules:

- Exclude the selected user.
- Exclude existing direct friends.
- Count each direct friend that connects to a candidate as one mutual friend.
- Include candidates with at least one mutual friend.
- Sort by mutual-friend count descending, then numeric user ID ascending.

Returns a list of tuples:

[
    ("4", 2),
    ("5", 1)
]

Returns an empty list if the selected user does not exist.

Algorithm equivalence

The naive and optimized implementations must produce equivalent recommendation rankings and mutual-friend counts for the same graph and selected user.

The optimized implementation must retain queue-based BFS limited to exactly two hops. It must not be replaced by CSR or another algorithm as the main recommendation approach.

5. Dataset Generation

File: "backend/datasets/generate_data.py"

Main functions:

- "generate_dataset(num_users, num_friendships, seed=42)"
- "save_dataset(graph, filename)"

Dataset requirements:

- User IDs range from 1 to the total number of users.
- Friendships are undirected.
- Self-loops and duplicate friendships are rejected.
- The requested number of unique friendships must be generated.
- The same seed and input dimensions must produce the same graph.
- JSON output uses string user IDs and string adjacency values.
- Dataset saving uses a temporary file before replacing the destination file.

Dataset specifications

Users| Friendships| Classification
1,000| 3,000| Original dataset
10,000| 30,000| Original dataset
50,000| 200,000| Original dataset
100,000| 500,000| Original dataset
500,000| 2,000,000| Original dataset
1,000,000| 5,000,000| Additional scalability extension

All six datasets should be preserved in the project.

6. FastAPI Backend

File: "backend/main.py"

The backend loads datasets from "backend/datasets" and caches the most recently loaded graph using "lru_cache(maxsize=1)".

Supported dataset sizes:

"1000, 10000, 50000, 100000, 500000, 1000000"

API endpoints

GET /

Returns a welcome message and API running status.

GET /recommend/{user_id}?dataset_size=1000

Returns the selected user's direct and second-degree connections.

Response structure:

{
  "user_id": "1",
  "first_degree": [
    {
      "user_id": "2",
      "degree": 1
    }
  ],
  "second_degree": [
    {
      "user_id": "4",
      "degree": 2,
      "mutual_friends": 1
    }
  ],
  "total_first_degree": 1,
  "total_recommendations": 1
}

The response contains:

- "first_degree": Direct friends.
- "second_degree": Eligible two-hop recommendations.
- "total_first_degree": Number of direct friends.
- "total_recommendations": Number of recommendations.

Error handling:

- Invalid or non-numeric user ID: HTTP 400.
- Unsupported dataset size: HTTP 400.
- User not found: HTTP 404.
- Missing dataset file: HTTP 404.

POST /chat

Accepts a JSON request containing a message.

The request model validates messages with a minimum length of 1 and maximum length of 1,000 characters.

Returns a JSON response containing a chatbot reply.

The API currently has no authentication.

CORS

Frontend origins are configured through the "FRONTEND_ORIGINS" environment variable. The default origins support local development on ports 3000 and 5173.

7. Correctness and Benchmarking

The following scripts are maintained under "backend/":

- "compare_correctness.py": Compares naive and optimized recommendation results.
- "compare_benchmark.py": Measures and compares algorithm performance.
- "compare_algorithms.py": Runs an additional algorithm comparison.
- "benchmark_optimized.py": Benchmarks the optimized algorithm.
- "plot_benchmark_results.py": Generates benchmark visualizations.
- "test_dataset.py": Contains dataset-related checks.
- "test_optimized.py": Contains optimized-algorithm tests.

Benchmark comparisons should evaluate:

- Execution time.
- Number of users examined.
- Edges examined or traversed, according to the measurement definition.
- Memory usage.

Correctness comparisons must verify that both algorithms return the same recommendation rankings and mutual-friend counts.

Benchmark results and generated plots must be based on the corresponding completed benchmark output, not stale or incomplete data.

8. Frontend

The frontend is maintained under "frontend/".

Technology:

- React 19
- React DOM 19
- Vite 8
- ESLint

Main application files:

- "src/App.jsx"
- "src/App.css"
- "src/index.css"
- "src/main.jsx"

The frontend communicates with the backend through:

- "GET /recommend/{user_id}?dataset_size=..."
- "POST /chat"

The API base URL is configured in the frontend application.

9. Testing

The current test directory contains:

tests/
└── test_graph.py

Additional backend test scripts are maintained under "backend/".

New tests should verify:

- Graph operations.
- Naive recommendation correctness.
- BFS two-hop traversal.
- Exclusion of the selected user and direct friends.
- Mutual-friend counts.
- Ranking and tie-breaking.
- Equivalence between naive and optimized algorithms.
- API responses and error handling.

10. Development Conventions

- Preserve the existing project structure unless a change is necessary and agreed upon.
- Keep the optimized recommendation algorithm queue-based BFS with an exact two-hop limit.
- Avoid unnecessary changes to working code.
- Keep the original datasets and the additional scalability dataset.
- Exclude virtual environments, Python cache files, and temporary generated files from Git.
- Use clear function names and meaningful comments.
- Comments should explain why a particular implementation choice is made.
- Add appropriate docstrings to new modules and functions.
- Update this contract when the actual project architecture or API behavior changes.