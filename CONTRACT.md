```text
# CONTRACT (every file must follow this)

Stack: Python 3.10+, FastAPI, pytest, React with Vite. No authentication.

## Files
backend/__init__.py, backend/app/__init__.py
backend/app/graph.py, recommender_bfs.py, recommender_naive.py,
  generator.py, data.py, main.py
tests/test_graph.py, test_bfs.py, test_naive.py, test_equivalence.py, test_api.py
benchmark/__init__.py, run_benchmark.py, plot.py, results/
frontend/
requirements.txt, .gitignore, README.md

## Graph (graph.py)
Undirected graph, integer user IDs, adjacency sets.
class Graph: add_user(u), add_friendship(u, v) -> bool (False for a
self-loop or duplicate), neighbors(u) -> set (KeyError if unknown),
has_user(u), users(), num_users, num_edges.

## Recommenders
recommend(graph, user_id) -> (recommendations, stats)
recommendations: list of {"user_id": int, "mutual_friends": [sorted ids],
  "mutual_count": int}
Order: mutual_count descending, then user_id ascending.
Never include the target or a direct friend. Unknown user raises KeyError.
stats: {"users_examined": int, "edges_traversed": int, "candidates": int}

BFS stats: users_examined = distinct users reached, excluding the target.
edges_traversed = adjacency entries read at depth 0 and depth 1.
Naive stats: users_examined = every user looped over, including skipped ones.
edges_traversed = target's friend entries checked against each eligible user.
candidates = users with at least one mutual friend (same in both).
The two recommenders must not import each other.

## Generator (generator.py)
generate(num_users, num_edges, seed=42) -> Graph
IDs 1..num_users, exactly num_edges unique edges, same seed gives same graph.

## API
GET /api/health -> {"status": "ok"}
GET /api/stats -> {"users": int, "friendships": int}
GET /api/recommendations/{user_id}?method=bfs|naive&limit=20
  -> {"user_id", "method", "latency_ms", "friends_count",
      "recommendations", "stats"}
  limit is 1 to 100 and applied after ranking.
  Unknown user: 404. User with no friends: 200 with an empty list.
GET /api/benchmarks -> contents of benchmark/results/results.json (404 if missing)

## Code style
Short docstring in every file and function. Comments explain WHY.
```