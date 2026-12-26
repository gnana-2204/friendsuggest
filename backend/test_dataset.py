import json
from backend.algorithms.optimized import recommend_friends

# Load the generated dataset
with open("backend/datasets/dataset_100000.json", "r") as file:
    graph_data = json.load(file)

# Convert friendship lists into sets
graph = {
    user: set(friends)
    for user, friends in graph_data.items()
}

# Test recommendations for user 1
result = recommend_friends(graph, "1")

print("Total users:", len(graph))
print("\nFriend recommendations for User 1:")

for user, count in result[:10]:
    print(f"User {user} -> {count} mutual friends")

print("\nTotal recommendations:", len(result))