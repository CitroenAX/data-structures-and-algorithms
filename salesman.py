def salesman(city_map: list) -> list:
    """Return the cheapest tour that starts and ends at city 0."""
    city_count = len(city_map)

    if any(len(row) != city_count for row in city_map):
        raise ValueError("city_map must be a square distance matrix")

    if city_count == 0:
        return []
    if city_count == 1:
        return [0, 0]

    # Start with a simple tour to obtain an initial upper bound.
    unvisited_cities = list(range(1, city_count))
    best_path = [0]

    while unvisited_cities:
        current_city = best_path[-1]
        next_city = min(
            unvisited_cities,
            key=lambda city: city_map[current_city][city]
        )
        best_path.append(next_city)
        unvisited_cities.remove(next_city)

    best_path.append(0)
    best_cost = sum(
        city_map[best_path[index]][best_path[index + 1]]
        for index in range(city_count)
    )

    path = [0]
    visited = [False] * city_count
    visited[0] = True

    def lower_bound(current_city: int) -> float:
        """Estimate the remaining cost of completing the partial tour."""
        unvisited = [
            city for city in range(1, city_count)
            if not visited[city]
        ]

        # Outgoing edge estimate.
        outgoing_cost = 0
        outgoing_sources = [current_city] + unvisited

        for source in outgoing_sources:
            if source == current_city:
                destinations = unvisited
            else:
                destinations = [
                    city for city in outgoing_sources
                    if city != source
                ] + [0]

            if destinations:
                outgoing_cost += min(
                    city_map[source][destination]
                    for destination in destinations
                )

        # Incoming edge estimate.
        incoming_cost = 0

        for destination in unvisited:
            sources = [
                city for city in outgoing_sources
                if city != destination
            ]
            if sources:
                incoming_cost += min(
                    city_map[source][destination]
                    for source in sources
                )

        closing_sources = unvisited if unvisited else [current_city]
        incoming_cost += min(
            city_map[source][0]
            for source in closing_sources
        )

        return max(outgoing_cost, incoming_cost)

    def search(current_city: int, visited_count: int, cost_so_far: float) -> None:
        nonlocal best_cost, best_path

        if visited_count == city_count:
            tour_cost = cost_so_far + city_map[current_city][0]
            if tour_cost < best_cost:
                best_cost = tour_cost
                best_path = path + [0]
            return

        if cost_so_far + lower_bound(current_city) >= best_cost:
            return

        next_cities = [
            city for city in range(1, city_count)
            if not visited[city]
        ]
        next_cities.sort(
            key=lambda city: city_map[current_city][city]
        )

        for next_city in next_cities:
            visited[next_city] = True
            path.append(next_city)

            search(
                next_city,
                visited_count + 1,
                cost_so_far + city_map[current_city][next_city]
            )

            path.pop()
            visited[next_city] = False

    search(0, 1, 0)
    return best_path


if __name__ == "__main__":
    city_map = [
        [0, 12, 19, 16, 29],
        [12, 0, 27, 25, 5],
        [19, 27, 0, 8, 4],
        [16, 25, 8, 0, 14],
        [29, 5, 4, 14, 0]
    ]

    path = salesman(city_map)

    cost = 0
    for index in range(len(city_map)):
        cost += city_map[path[index]][path[index + 1]]

    print(path)
    print(cost)