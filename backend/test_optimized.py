from backend.algorithms.optimized import recommend_friends

graph = {
    "1": {"2", "3"},
    "2": {"1", "4", "5"},
    "3": {"1", "4", "6"},
    "4": {"2", "3"},
    "5": {"2"},
    "6": {"3"},
    "7": {"8"},
    "8": {"7"}
}

result = recommend_friends(graph, "1")
expected = [("4", 2), ("5", 1), ("6", 1)]

assert result == expected, f"Expected {expected}, but got {result}"

print("TEST PASSED!")

print("Optimized Friend Recommendations:")

for user, count in result:
    print(f"{user} -> {count} mutual friends")
graph2 = {
    "1": set()
}
    # Test 2: User has no friends

result2 = recommend_friends(graph2, "1")
assert result2 == []
print("Test 2 passed: No friends")


# Test 3: User has direct friends but no recommendations
graph3 = {
    "1": {"2", "3"},
    "2": {"1"},
    "3": {"1"}
}

result3 = recommend_friends(graph3, "1")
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