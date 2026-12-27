import json
import os
import random
import time

from backend.algorithms.naive import naive_friend_suggestions
from backend.algorithms.optimized import recommend_friends


# Load the 1,000-user dataset
DATASET_PATH = os.path.join(
    os.path.dirname(__file__),
    "datasets",
    "dataset_1000.json"
)


def load_graph():
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)

    return {
        str(user): set(map(str, friends))
        for user, friends in data.items()
    }


# Convert both algorithms' results into the same format
def normalize_naive(results):
    return [
        (item["user_id"], item["mutual_friends"])
        for item in results
    ]


def normalize_optimized(results):
    return [
        (user_id, mutual_count)
        for user_id, mutual_count in results
    ]


def main():
    graph = load_graph()

    rng = random.Random(42)
    target_users = rng.sample(
        list(graph.keys()),
        min(100, len(graph))
    )

    naive_time = 0
    optimized_time = 0
    matching_users = 0

    print("Comparing Naive and Optimized Algorithms")
    print("------------------------------------------")

    for user_id in target_users:

        start = time.perf_counter()
        naive_result = naive_friend_suggestions(graph, user_id)
        naive_time += time.perf_counter() - start

        start = time.perf_counter()
        optimized_result = recommend_friends(graph, user_id)
        optimized_time += time.perf_counter() - start

        naive_result = normalize_naive(naive_result)
        optimized_result = normalize_optimized(optimized_result)

        if naive_result == optimized_result:
            matching_users += 1
        else:
            print(f"\nMismatch for user: {user_id}")
            print("Naive:", naive_result[:10])
            print("Optimized:", optimized_result[:10])

    print("\nComparison Summary")
    print("------------------")
    print("Total target users:", len(target_users))
    print("Matching results:", matching_users)
    print("Mismatching results:", len(target_users) - matching_users)
    print(f"Naive total time: {naive_time:.6f} seconds")
    print(f"Optimized total time: {optimized_time:.6f} seconds")

    if matching_users == len(target_users):
        print("\nSUCCESS: Both algorithms produce identical rankings.")
    else:
        print("\nFAILURE: Investigate the mismatching results.")


if __name__ == "__main__":
    main()