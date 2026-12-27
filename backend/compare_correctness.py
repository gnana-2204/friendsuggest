import json
import random
from pathlib import Path

from backend.algorithms.naive import naive_friend_suggestions
from backend.algorithms.optimized import recommend_friends


DATASET_FOLDER = Path(__file__).parent / "datasets"

DATASETS = {
    1000: "dataset_1000.json",
    10000: "dataset_10000.json",
    50000: "dataset_50000.json",
    100000: "dataset_100000.json",
    500000: "dataset_500000.json",
    1000000: "dataset_1000000.json"
}

QUERY_COUNT = 100


def load_graph(size):
    path = DATASET_FOLDER / DATASETS[size]

    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    return {
        str(user): set(map(str, friends))
        for user, friends in data.items()
    }


def normalize_naive(results):
    return [
        (item["user_id"], item["mutual_friends"])
        for item in results
    ]


def main():
    for size in DATASETS:
        print(f"\nChecking {size:,} users")

        graph = load_graph(size)

        rng = random.Random(42 + size)
        targets = rng.sample(
            list(graph.keys()),
            min(QUERY_COUNT, len(graph))
        )

        matches = 0

        for user_id in targets:
            naive = normalize_naive(
                naive_friend_suggestions(graph, user_id)
            )

            optimized = recommend_friends(graph, user_id)

            if naive == optimized:
                matches += 1
            else:
                print("Mismatch for user:", user_id)

        print("Total tested:", len(targets))
        print("Matching:", matches)
        print("Mismatching:", len(targets) - matches)

        del graph

    print("\nCorrectness verification completed.")


if __name__ == "__main__":
    main()