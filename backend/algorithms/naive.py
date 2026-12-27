def naive_friend_suggestions(graph, target_user):

    if target_user not in graph:
        return []

    direct_friends = set(graph[target_user])
    suggestions = []

    for candidate in graph:
        if candidate == target_user:
            continue

        if candidate in direct_friends:
            continue

        mutual = direct_friends.intersection(set(graph[candidate]))
        count = len(mutual)

        if count > 0:
            suggestions.append({
                "user_id": candidate,
                "mutual_friends": count
            })

    suggestions.sort(key=lambda x: (-x["mutual_friends"], int(x["user_id"])))

    return suggestions
