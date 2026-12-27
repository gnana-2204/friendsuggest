import csv
import gc
import json
import random
import time
import tracemalloc
from pathlib import Path

from backend.algorithms.naive import naive_friend_suggestions
from backend.algorithms.optimized import recommend_friends


# Dataset folder
DATASET_FOLDER = Path(__file__).parent / "datasets"

# Required dataset sizes
DATASETS = {
    1000: "dataset_1000.json",
    10000: "dataset_10000.json",
    50000: "dataset_50000.json",
    100000: "dataset_100000.json",
    500000: "dataset_500000.json",
    1000000: "dataset_1000000.json"
}

# Benchmark settings
QUERY_COUNT = 100
REPETITIONS = 5


# Load dataset
def load_graph(dataset_size):
    path = DATASET_FOLDER / DATASETS[dataset_size]

    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    graph = {
        str(user): set(map(str, friends))
        for user, friends in data.items()
    }

    return graph


# Measure naive algorithm work
def measure_naive_work(graph, user_id, recommendations):
    direct_friends = graph.get(user_id, set())

    # Naive algorithm examines every other user
    users_examined = len(graph) - 1

    # Estimate membership probes during set intersections.
    edges_examined = sum(
        min(len(direct_friends), len(graph[candidate]))
        for candidate in graph
        if candidate != user_id
        and candidate not in direct_friends
    )

    unique_candidates = len(recommendations)

    return users_examined, edges_examined, unique_candidates


# Measure optimized algorithm work
def measure_optimized_work(graph, user_id, recommendations):
    direct_friends = graph.get(user_id, set())

    # Optimized algorithm expands direct friends
    users_examined = len(direct_friends)

    # Count friendship entries explored during two-hop traversal
    edges_examined = sum(
        len(graph.get(friend, set()))
        for friend in direct_friends
    )

    unique_candidates = len(recommendations)

    return users_examined, edges_examined, unique_candidates


# Benchmark one algorithm
def run_algorithm(graph, query_users, algorithm_name):

    if algorithm_name == "naive":
        algorithm = naive_friend_suggestions
        work_counter = measure_naive_work
    else:
        algorithm = recommend_friends
        work_counter = measure_optimized_work

    latency_values = []

    total_users_examined = 0
    total_edges_examined = 0
    total_unique_candidates = 0

    gc.collect()
    tracemalloc.start()

    baseline_memory, _ = tracemalloc.get_traced_memory()

    peak_additional_memory = 0

    for repetition in range(REPETITIONS):

        print(
            f"  {algorithm_name.title()} - "
            f"Repetition {repetition + 1}/{REPETITIONS}"
        )

        for user_id in query_users:

            start = time.perf_counter()

            recommendations = algorithm(graph, user_id)

            elapsed = (
                time.perf_counter() - start
            ) * 1000

            latency_values.append(elapsed)

            users, edges, candidates = work_counter(
                graph,
                user_id,
                recommendations
            )

            total_users_examined += users
            total_edges_examined += edges
            total_unique_candidates += candidates

        # Measure additional peak memory
        _, current_peak = tracemalloc.get_traced_memory()

        peak_additional_memory = max(
            peak_additional_memory,
            current_peak - baseline_memory
        )

    tracemalloc.stop()

    total_queries = len(latency_values)

    return {
        "algorithm": algorithm_name,

        "average_latency_ms": round(
            sum(latency_values) / total_queries, 4
        ),

        "average_users_examined": round(
            total_users_examined / total_queries, 2
        ),

        "average_edges_examined": round(
            total_edges_examined / total_queries, 2
        ),

        "average_unique_candidates": round(
            total_unique_candidates / total_queries, 2
        ),

        "peak_additional_memory_mb": round(
            peak_additional_memory / (1024 * 1024), 2
        ),
    }


# Benchmark one dataset
def benchmark_dataset(dataset_size):

    print("\n" + "=" * 50)
    print(f"DATASET: {dataset_size:,} USERS")
    print("=" * 50)

    graph = load_graph(dataset_size)

    print(f"Dataset loaded: {len(graph):,} users")

    # Select the same 100 target users for both algorithms
    rng = random.Random(42 + dataset_size)

    query_users = rng.sample(
        list(graph.keys()),
        min(QUERY_COUNT, len(graph))
    )

    results = []

    algorithms = ["naive", "optimized"]

    for algorithm_name in algorithms:

        result = run_algorithm(
            graph,
            query_users,
            algorithm_name
        )

        result["dataset_users"] = dataset_size
        result["queries"] = len(query_users)
        result["repetitions"] = REPETITIONS

        results.append(result)

    # Display results
    for result in results:

        print(f"\n{result['algorithm'].upper()} RESULTS")

        for key, value in result.items():

            if key != "algorithm":
                print(f"{key}: {value}")

    del graph
    gc.collect()

    return results


# Main benchmark
def main():

    output_path = (
        Path(__file__).parent
        / "benchmark_comparison_results.csv"
    )

    fieldnames = [
        "dataset_users",
        "algorithm",
        "queries",
        "repetitions",
        "average_latency_ms",
        "average_users_examined",
        "average_edges_examined",
        "average_unique_candidates",
        "peak_additional_memory_mb",
    ]

    all_results = []

    for size in DATASETS:

        results = benchmark_dataset(size)

        all_results.extend(results)

        # Save after every dataset so completed results are preserved
        with open(
            output_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()
            writer.writerows(all_results)

        print(f"\nResults saved for {size:,} users.")

    print("\n" + "=" * 50)
    print("NAIVE VS OPTIMIZED BENCHMARK COMPLETED")
    print(f"CSV saved at: {output_path}")
    print("=" * 50)


if __name__ == "__main__":
    main()