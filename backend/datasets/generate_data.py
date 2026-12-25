import random
import json
import os


def generate_dataset(num_users, num_friendships):
    graph = {str(i): set() for i in range(1, num_users + 1)}

    friendships = set()

    while len(friendships) < num_friendships:
        user1 = random.randint(1, num_users)
        user2 = random.randint(1, num_users)

        if user1 == user2:
            continue

        edge = (min(user1, user2), max(user1, user2))

        if edge in friendships:
            continue

        friendships.add(edge)
        graph[str(user1)].add(str(user2))
        graph[str(user2)].add(str(user1))

    return graph


def save_dataset(graph, filename):
    filepath = os.path.join(os.path.dirname(__file__), filename)

    data = {
        user: sorted(friends, key=int)
        for user, friends in graph.items()
    }

    with open(filepath, "w") as file:
        json.dump(data, file)

    print(f"Saved: {filename}")


if __name__ == "__main__":

    random.seed(42)

    datasets = [
        (10000, 30000),
        (50000, 200000),
        (100000, 500000),
        (500000, 2000000)
    ]

    for users, friendships in datasets:
        print(f"\nGenerating {users} users...")

        graph = generate_dataset(users, friendships)

        filename = f"dataset_{users}.json"
        save_dataset(graph, filename)

        print("Users:", len(graph))
        print("Friendships:",
              sum(len(friends) for friends in graph.values()) // 2)

        del graph

    print("\nAll datasets generated!")
    