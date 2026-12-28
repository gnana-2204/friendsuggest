from collections import defaultdict, deque


def recommend_friends(graph, user_id):
    """
    Genuine queue-based BFS limited to exactly two hops.

    Returns:
        List of (user_id, mutual_friend_count), ranked by:
        1. Mutual friends descending
        2. Numeric user ID ascending
    """

    if user_id not in graph:
        return []

    direct_friends = set(graph[user_id])
    mutual_counts = defaultdict(int)

    # Start BFS from the selected user at depth 0.
    queue = deque([(user_id, 0)])
    visited = {user_id}

    while queue:
        current_user, depth = queue.popleft()

        # Never expand beyond two hops.
        if depth == 2:
            continue

        for neighbor in graph.get(current_user, set()):

            next_depth = depth + 1

            # Count every path from a direct friend
            # to a valid second-degree candidate.
            if (
                next_depth == 2
                and neighbor != user_id
                and neighbor not in direct_friends
            ):
                mutual_counts[neighbor] += 1

            # Enqueue each node only once.
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, next_depth))

    recommendations = sorted(
        mutual_counts.items(),
        key=lambda item: (-item[1], int(item[0]))
    )

    return recommendations