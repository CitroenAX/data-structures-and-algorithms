def salesman(city_map: list) -> list:
    """Return a minimum-cost tour starting and ending at city 0."""
    city_count = len(city_map)
    if any(len(row) != city_count for row in city_map):
        raise ValueError("city_map must be a square distance matrix")

    if city_count == 0:
        return []
    if city_count == 1:
        return [0, 0]

    # A nearest-neighbor tour gives branch-and-bound an early upper bound.
    remaining = set(range(1, city_count))
    best_path = [0]
    while remaining:
        current = best_path[-1]
        next_city = min(remaining, key=lambda city: city_map[current][city])
        best_path.append(next_city)
        remaining.remove(next_city)
    best_path.append(0)
    best_cost = sum(
        city_map[best_path[index]][best_path[index + 1]]
        for index in range(city_count)
    )

    path = [0]
    visited = [False] * city_count
    visited[0] = True

    def lower_bound(current: int, unvisited: list) -> float:
        # Every completion needs one outgoing edge per source and one incoming
        # edge per destination; the larger of these independent minima is a
        # valid, inexpensive lower bound on its remaining cost.
        outgoing = 0
        for source in [current] + unvisited:
            if source == current:
                destinations = unvisited
            else:
                destinations = [city for city in unvisited if city != source] + [0]
            if not destinations:
                return float("inf")
            outgoing += min(city_map[source][destination] for destination in destinations)

        incoming = 0
        for destination in unvisited:
            sources = [current] + [city for city in unvisited if city != destination]
            if not sources:
                return float("inf")
            incoming += min(city_map[source][destination] for source in sources)

        closing_sources = unvisited if unvisited else [current]
        incoming += min(city_map[source][0] for source in closing_sources)
        return max(outgoing, incoming)

    def search(current: int, cost: float, remaining_cities: int) -> None:
        nonlocal best_cost, best_path

        if remaining_cities == 0:
            total_cost = cost + city_map[current][0]
            if total_cost < best_cost:
                best_cost = total_cost
                best_path = path + [0]
            return

        unvisited = [city for city in range(1, city_count) if not visited[city]]
        if cost + lower_bound(current, unvisited) >= best_cost:
            return

        candidates = sorted(unvisited, key=lambda city: city_map[current][city])
        for city in candidates:
            visited[city] = True
            path.append(city)
            search(city, cost + city_map[current][city], remaining_cities - 1)
            path.pop()
            visited[city] = False

    search(0, 0, city_count - 1)
    return best_path
