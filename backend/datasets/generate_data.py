import random
import json
import os


DATASET_FOLDER = os.path.dirname(os.path.abspath(__file__))

DATASETS = [
    (1000, 3000),
    (10000, 30000),
    (50000, 200000),
    (100000, 500000),
    (500000, 2000000),
    (1000000, 5000000)
]


def generate_dataset(num_users, num_friendships, seed=42):
    rng = random.Random(seed)

    # Each user's set stores their direct friends.
    graph = [set() for _ in range(num_users)]

    friendships_created = 0

    while friendships_created < num_friendships:
        user1 = rng.randrange(num_users)
        user2 = rng.randrange(num_users)

        if user1 == user2:
            continue

        if user2 in graph[user1]:
            continue

        graph[user1].add(user2)
        graph[user2].add(user1)

        friendships_created += 1

        if friendships_created % 500000 == 0:
            print(
                f"Generated {friendships_created:,} "
                f"/ {num_friendships:,} friendships"
            )

    return graph


def save_dataset(graph, filename):
    filepath = os.path.join(DATASET_FOLDER, filename)
    temp_filepath = filepath + ".tmp"

    try:
        with open(temp_filepath, "w", encoding="utf-8") as file:
            file.write("{")

            for index, friends in enumerate(graph):
                if index > 0:
                    file.write(",")

                user_id = str(index + 1)

                file.write(json.dumps(user_id))
                file.write(":")

                friend_ids = sorted(friend + 1 for friend in friends)

                json.dump(
                    [str(friend) for friend in friend_ids],
                    file
                )

                if (index + 1) % 100000 == 0:
                    print(f"Saved {index + 1:,} users")

            file.write("}")

        os.replace(temp_filepath, filepath)
        print(f"Saved successfully: {filename}")

    except Exception:
        print("Dataset saving failed. Existing dataset was preserved.")
        raise


if __name__ == "__main__":

    for users, friendships in DATASETS:
        filename = f"dataset_{users}.json"
        filepath = os.path.join(DATASET_FOLDER, filename)

        if os.path.exists(filepath):
            print(f"\nAlready exists, skipping: {filename}")
            continue

        print(f"\nGenerating {users:,} users...")
        print(f"Required friendships: {friendships:,}")

        graph = generate_dataset(users, friendships)

        actual_friendships = sum(
            len(friends) for friends in graph
        ) // 2

        print("Total users:", len(graph))
        print("Total friendships:", actual_friendships)

        if actual_friendships != friendships:
            raise RuntimeError("Friendship count verification failed")

        save_dataset(graph, filename)

        del graph

    print("\nMissing datasets generated successfully!")