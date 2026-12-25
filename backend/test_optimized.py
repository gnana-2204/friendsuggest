from algorithms.optimized import recommend_friends

graph = {
    "A": {"B", "C"},
    "B": {"A", "D", "E"},
    "C": {"A", "D", "F"},
    "D": {"B", "C"},
    "E": {"B"},
    "F": {"C"},
    "G": {"H"},
    "H": {"G"}
}

result = recommend_friends(graph, "A")

print("Optimized Friend Recommendations:")

for user, count in result:
    print(f"{user} -> {count} mutual friends")