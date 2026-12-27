from collections import defaultdict


def recommend_friends(graph, user_id):
    """
    Optimized two-hop friend recommendation algorithm.
    """

    direct_friends = graph.get(user_id, set())
    mutual_counts = defaultdict(int)

    # Explore friends of the target user's friends
    for friend in direct_friends:
        for candidate in graph.get(friend, set()):

            # Exclude the target user and existing friends
            if candidate == user_id or candidate in direct_friends:
                continue

            mutual_counts[candidate] += 1

    # Sort by mutual friends (descending),
    # then user ID (ascending)
    recommendations = sorted(
    mutual_counts.items(),
    key=lambda item: (
        -item[1],
        (0, int(item[0])) if item[0].isdigit() else (1, item[0])
    )
)

    return recommendations
