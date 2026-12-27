from backend.algorithms.optimized import recommend_friends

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
expected = [("D", 2), ("E", 1), ("F", 1)]

assert result == expected, f"Expected {expected}, but got {result}"

print("TEST PASSED!")

print("Optimized Friend Recommendations:")

for user, count in result:
    print(f"{user} -> {count} mutual friends")
graph2 = {
    "A": set()
}
    # Test 2: User has no friends

result2 = recommend_friends(graph2, "A")
assert result2 == []
print("Test 2 passed: No friends")


# Test 3: User has direct friends but no recommendations
graph3 = {
    "A": {"B", "C"},
    "B": {"A"},
    "C": {"A"}
}

result3 = recommend_friends(graph3, "A")
assert result3 == []
print("Test 3 passed: No second-degree recommendations")
# Test 4: Ranking and tie-breaking

graph4 = {
    "1": {"3", "4"},
    "3": {"1", "2", "10", "20"},
    "4": {"1", "11", "20"},
    "2": {"3"},
    "10": {"3"},
    "11": {"4"},
    "20": {"3", "4"}
}

result4 = recommend_friends(graph4, "1")

expected4 = [
    ("20", 2),
    ("2", 1),
    ("10", 1),
    ("11", 1)
]

assert result4 == expected4, f"Expected {expected4}, got {result4}"

print("Test 4 passed: Ranking and tie-breaking")