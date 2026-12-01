def salesman(city_map: list) -> list:
    """Return the cheapest tour that starts and ends at city 0."""
    city_count = len(city_map)

    # Validate that the matrix is square.
    for row in city_map:
        if len(row) != city_count:
            raise ValueError("city_map must be a square distance matrix")

    if city_count == 0:
        return []

    if city_count == 1:
        return [0, 0]

    # Find a first possible tour using the nearest-neighbor method.
    unvisited_cities = []
    for city in range(1, city_count):
        unvisited_cities.append(city)

    best_path = [0]

    while unvisited_cities:
        current_city = best_path[-1]
        next_city = unvisited_cities[0]

        for city in unvisited_cities:
            if city_map[current_city][city] < city_map[current_city][next_city]:
                next_city = city

        best_path.append(next_city)
        unvisited_cities.remove(next_city)

    best_path.append(0)

    best_cost = 0
    for index in range(city_count):
        best_cost += city_map[best_path[index]][best_path[index + 1]]

    path = [0]
    visited = [False] * city_count
    visited[0] = True

    def lower_bound(current_city: int) -> float:
        """Estimate the remaining cost of finishing this partial tour."""
        unvisited = []
        for city in range(1, city_count):
            if not visited[city]:
                unvisited.append(city)

        # Estimate outgoing edges.
        outgoing_cost = 0

        outgoing_sources = [current_city]
        for city in unvisited:
            outgoing_sources.append(city)

        for source in outgoing_sources:
            destinations = []

            if source == current_city:
                for city in unvisited:
                    destinations.append(city)
            else:
                for city in outgoing_sources:
                    if city != source:
                        destinations.append(city)
                destinations.append(0)

            if destinations:
                lowest_destination_cost = city_map[source][destinations[0]]

                for destination in destinations:
                    edge_cost = city_map[source][destination]
                    if edge_cost < lowest_destination_cost:
                        lowest_destination_cost = edge_cost

                outgoing_cost += lowest_destination_cost

        # Estimate incoming edges.
        incoming_cost = 0

        for destination in unvisited:
            sources = []
            for city in outgoing_sources:
                if city != destination:
                    sources.append(city)

            if sources:
                lowest_source_cost = city_map[sources[0]][destination]

                for source in sources:
                    edge_cost = city_map[source][destination]
                    if edge_cost < lowest_source_cost:
                        lowest_source_cost = edge_cost

                incoming_cost += lowest_source_cost

        closing_sources = unvisited
        if not closing_sources:
            closing_sources = [current_city]

        lowest_closing_cost = city_map[closing_sources[0]][0]
        for source in closing_sources:
            edge_cost = city_map[source][0]
            if edge_cost < lowest_closing_cost:
                lowest_closing_cost = edge_cost

        incoming_cost += lowest_closing_cost

        if outgoing_cost > incoming_cost:
            return outgoing_cost
        return incoming_cost

    def search(current_city: int, visited_count: int, cost_so_far: int) -> None:
        nonlocal best_cost, best_path

        if visited_count == city_count:
            total_cost = cost_so_far + city_map[current_city][0]

            if total_cost < best_cost:
                best_cost = total_cost
                best_path = []
                for city in path:
                    best_path.append(city)
                best_path.append(0)

            return

        estimated_cost = cost_so_far + lower_bound(current_city)
        if estimated_cost >= best_cost:
            return

        next_cities = []
        for city in range(1, city_count):
            if not visited[city]:
                next_cities.append(city)

        # Sort without a lambda function.
        for first in range(len(next_cities)):
            for second in range(first + 1, len(next_cities)):
                first_city = next_cities[first]
                second_city = next_cities[second]

                if city_map[current_city][second_city] < city_map[current_city][first_city]:
                    next_cities[first], next_cities[second] = next_cities[second], next_cities[first]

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