FriendSuggest — Discover Connections Beyond Your Network

A graph-based friend recommendation system that identifies meaningful new connections through mutual friendships.

---

1. What is FriendSuggest?

Imagine being part of a social network where you already have a group of friends. What if the system could identify other people you might want to connect with based on the friends you have in common?

That's the idea behind FriendSuggest.

FriendSuggest is a social network recommendation system that analyzes friendship connections using graph-based algorithms. It identifies friends-of-friends, calculates mutual connections, and recommends potential new friends.

The project focuses on comparing a straightforward recommendation approach with an optimized two-hop recommendation approach to understand how algorithm design affects performance as a network grows.

2. The Idea Behind the Project

Social networks can be represented as graphs:

- Nodes: Represent individual users.
- Edges: Represent friendships between users.
- Mutual Friends: Users connected to both the target user and a potential recommendation.

For example:

If Alice is friends with Bob and Carol, and Bob and Carol are both connected to David, David may be a potential friend recommendation for Alice.

FriendSuggest uses these connections to identify and rank recommendations.

3. How Does It Work?

The recommendation process follows a few simple rules:

1. Select a target user.
2. Identify their existing friends.
3. Explore other users who share mutual connections.
4. Exclude the target user and their existing friends.
5. Count the mutual friends for each potential recommendation.
6. Rank recommendations based on the number of mutual friends.

Ranking rule: More mutual friends means a higher recommendation priority. If two users have the same count, the lower numeric user ID comes first.

4. Algorithms Implemented

FriendSuggest implements two approaches to the same recommendation problem.

Approach 1 — Naive Algorithm

The Naive algorithm examines users across the graph and calculates how many mutual friends they share with the target user.

How it works:

- Iterates through the users in the network.
- Skips the target user and existing friends.
- Calculates mutual connections.
- Ranks the eligible recommendations.

This provides a straightforward baseline for comparison.

Approach 2 — Optimized Algorithm

The Optimized algorithm focuses on exploring the target user's two-hop neighborhood — friends and friends-of-friends.

How it works:

- Starts with the target user's direct friends.
- Explores the connections of those friends.
- Counts how often each eligible candidate appears.
- Excludes existing friends and the target user.
- Sorts the recommendations by mutual-friend count.

Instead of scanning every user, this approach focuses on the relevant connections.

5. Why Compare Both Algorithms?

An algorithm that works well on a small network may not perform equally well on a much larger one.

To understand this difference, FriendSuggest compares both approaches using multiple network sizes.

The comparison helps evaluate:

- Recommendation execution time.
- Number of users examined.
- Estimated friendship relationship examination work.
- Number of unique recommendation candidates.
- Additional memory consumption.

The objective is to understand how the two approaches behave as the network scales.

6. Dataset Configuration

The algorithms are evaluated using five network sizes:

Dataset| Number of Users
Dataset 1| 1,000
Dataset 2| 10,000
Dataset 3| 50,000
Dataset 4| 100,000
Dataset 5| 500,000

Each dataset represents a different network scale, allowing performance comparisons under increasing workloads.

7. Technology Stack

Technology| Purpose
Python| Recommendation algorithms and backend logic
FastAPI| Backend API development
React| Frontend development
JavaScript| Frontend functionality
JSON| Graph dataset storage

8. Project Structure

friendsuggest/
│
├── backend/
│   ├── algorithms/
│   │   ├── naive.py
│   │   └── optimized.py
│   │
│   ├── datasets/
│   │
│   ├── main.py
│   ├── benchmark_optimized.py
│   ├── compare_benchmark.py
│   ├── compare_correctness.py
│   └── plot_benchmark_results.py
│
├── frontend/
│   └── src/
│
├── README.md
└── .gitignore

9. Getting Started

Prerequisites

- Python installed
- Node.js and npm installed
- Git installed

Step 1 — Clone the Repository

git clone https://github.com/SrijitaSriramoji/friendsuggest.git
cd friendsuggest

Step 2 — Start the Backend

Install the required Python dependencies from the project's dependency file.

Activate your Python virtual environment, then run:

uvicorn backend.main:app --reload

The API documentation can be accessed at:

http://127.0.0.1:8000/docs

Step 3 — Start the Frontend

Open another terminal:

cd frontend
npm install
npm run dev

Open the local development URL displayed in the terminal.

10. Performance Evaluation

The performance comparison is conducted using repeated queries across the five dataset sizes.

The results are recorded in:

"backend/benchmark_comparison_results.csv"

The evaluation includes:

- Average recommendation latency.
- Average users examined.
- Estimated friendship relationship examination work.
- Average unique candidates.
- Peak additional memory usage.

Benchmark Graphs

The generated graphs will illustrate the performance differences between the two algorithms.

- Recommendation latency comparison.
- Users examined comparison.
- Additional memory comparison.

Final benchmark values and graphs will be added after the evaluation is completed.

11. Correctness Verification

Performance alone is not enough. Both algorithms must also produce consistent recommendations.

FriendSuggest includes a separate correctness verification program that compares their recommendation outputs across the configured datasets.

The verification checks:

- Recommended user IDs.
- Mutual-friend counts.
- Recommendation ordering.
- Matching results between both approaches.

12. Project Objective

The main objective of FriendSuggest is to explore how graph-based recommendation algorithms can identify potential social connections and how optimization can improve performance as the network grows.

By implementing and evaluating two different approaches, the project demonstrates the importance of algorithm selection, correctness, and scalability in recommendation systems.

---

FriendSuggest — Connecting people through the power of graph algorithms.

Performance Benchmark Results

The Naive and Optimized friend recommendation algorithms were evaluated using six datasets of increasing sizes, ranging from 1,000 to 1,000,000 users.

Each algorithm was tested with 100 queries and 5 repetitions per dataset. Average execution latency was recorded to compare performance.

Latency Comparison

Dataset Size| Naive Algorithm (ms)| Optimized Algorithm (ms)
1,000| 1.3787| 0.0902
10,000| 17.2585| 0.0581
50,000| 88.0709| 0.1160
100,000| 244.2607| 0.1619
500,000| 963.2202| 0.1178
1,000,000| 2078.2494| 0.1668

Benchmark Graphs

1. Latency Comparison

"Benchmark Latency Comparison" (backend/benchmark_latency_comparison.png)

2. Users Examined Comparison

"Benchmark Users Examined" (backend/benchmark_users_examined.png)

3. Memory Comparison

"Benchmark Memory Comparison" (backend/benchmark_memory_comparison.png)

Correctness Verification

Both algorithms were tested using 100 randomly selected users from each of the six datasets.

- Total queries tested: 600
- Matching recommendations: 600
- Mismatches: 0

The results confirm that both algorithms produced identical ordered recommendations for all tested users.

Performance Observation

The Naive algorithm's execution time increases significantly as the dataset grows, whereas the Optimized algorithm maintains very low execution latency across all tested dataset sizes.

For the 1,000,000-user dataset, the Naive algorithm recorded an average latency of 2078.2494 ms, compared with 0.1668 ms for the Optimized algorithm.