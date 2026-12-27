import csv
import gc
import json
import random
import sys
import time
import tracemalloc
from pathlib import Path

from backend.algorithms.optimized import recommend_friends


DATASET_FOLDER = Path(__file__).parent / "datasets"

DATASETS = {
    1000: "dataset_1000.json",
    10000: "dataset_10000.json",
    50000: "dataset_50000.json",
    100000: "dataset_100000.json",
    500000: "dataset_500000.json",
    1000000: "dataset_1000000.json",
}

QUERY_COUNT = 100
REPETITIONS = 5


def load_graph(dataset_size):
    filename = DATASETS[dataset_size]
    path = DATASET_FOLDER / filename

    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    return {
        str(user): set(map(str, friends))
        for user, friends in data.items()
    }


def count_work(graph, user_id, recommendations):
    direct_friends = graph.get(user_id, set())

    examined_users = set()
    edges_traversed = 0
    candidates = set()

    for friend in direct_friends:
        examined_users.add(friend)

        for candidate in graph.get(friend, set()):
            edges_traversed += 1
            examined_users.add(candidate)

            if candidate != user_id and candidate not in direct_friends:
                candidates.add(candidate)

    return (
        len(examined_users),
        edges_traversed,
        len(candidates)
    )


def benchmark_dataset(dataset_size):
    print(f"\nBenchmarking dataset: {dataset_size:,} users")

    tracemalloc.start()

    graph = load_graph(dataset_size)

    print(f"Dataset loaded: {len(graph):,} users")

    query_count = min(QUERY_COUNT, len(graph))
    random.seed(42)
    query_users = random.sample(list(graph.keys()), query_count)

    latency_values = []
    total_users_examined = 0
    total_edges_traversed = 0
    total_unique_candidates = 0

    for repetition in range(REPETITIONS):
        print(f"Repetition {repetition + 1}/{REPETITIONS}")

        for user_id in query_users:
            start = time.perf_counter()

            recommendations = recommend_friends(graph, user_id)

            elapsed = (time.perf_counter() - start) * 1000
            latency_values.append(elapsed)

            examined, edges, candidates = count_work(
                graph, user_id, recommendations
            )

            total_users_examined += examined
            total_edges_traversed += edges
            total_unique_candidates += candidates

    average_latency = sum(latency_values) / len(latency_values)

    average_users_examined = (
        total_users_examined / len(latency_values)
    )

    average_edges_traversed = (
        total_edges_traversed / len(latency_values)
    )

    average_unique_candidates = (
        total_unique_candidates / len(latency_values)
    )

    current_memory, peak_memory = tracemalloc.get_traced_memory()
    peak_memory_mb = peak_memory / (1024 * 1024)

    tracemalloc.stop()

    result = {
        "dataset_users": dataset_size,
        "queries": query_count,
        "repetitions": REPETITIONS,
        "average_latency_ms": round(average_latency, 4),
        "average_users_examined": round(average_users_examined, 2),
        "average_edges_traversed": round(average_edges_traversed, 2),
        "average_unique_candidates": round(average_unique_candidates, 2),
        "peak_memory_mb": round(peak_memory_mb, 2),
    }

    print("\nRESULT:")
    for key, value in result.items():
        print(f"{key}: {value}")

    del graph
    gc.collect()

    return result


def main():
    if len(sys.argv) > 1:
        selected_sizes = [int(value) for value in sys.argv[1:]]
    else:
        selected_sizes = list(DATASETS.keys())

    for size in selected_sizes:
        if size not in DATASETS:
            print(f"Invalid dataset size: {size}")
            return

    output_path = (
        Path(__file__).parent / "benchmark_results_optimized.csv"
    )

    file_exists = output_path.exists() and output_path.stat().st_size > 0

    for size in selected_sizes:
        result = benchmark_dataset(size)

        with open(
            output_path, "a", newline="", encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(file, fieldnames=result.keys())

            if not file_exists:
                writer.writeheader()
                file_exists = True

            writer.writerow(result)

    print("\n================================")
    print("OPTIMIZED BENCHMARK COMPLETED")
    print(f"Results saved to: {output_path}")
    print("================================")
if __name__ == "__main__":
    main()