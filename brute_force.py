"""
brute_force.py
--------------
Brute Force (exhaustive search) for the Traveling Salesman Problem (TSP).

How it works:
    1. Fix the starting city.
    2. List all the other cities.
    3. Generate every possible order of those cities (permutations).
    4. For each order, build the full route (start -> order -> start)
       and add up its distance from the matrix.
    5. Keep the route with the shortest total distance.

Time complexity : O(n!)  - (n - 1)! orders, each needs about n additions.
Space complexity: O(n)   - permutations() yields one order at a time, so
                           only the current route and the best route are kept.
Type of solution: EXACT (always returns an optimal route).

Limitation: the number of routes explodes. 10 cities = 362,880 routes
(about 0.3 s in Python), but 15 cities = about 87 billion routes. That is
why main.py and benchmark.py only run Brute Force up to 10 cities.
"""

from itertools import permutations


def brute_force(matrix, start_city):
    """Find the shortest round trip that starts and ends at start_city.

    Args:
        matrix: n x n list of lists of distances.
        start_city: index of the city to start (and end) at.

    Returns:
        (route, total_distance)
        route: list of city indices, starting AND ending at start_city
               e.g. [0, 1, 3, 2, 0]
        total_distance: length of the full round trip (including return).
    """
    n = len(matrix)

    if n == 0:
        raise ValueError("Distance matrix is empty.")
    if not 0 <= start_city < n:
        raise ValueError(f"Start city {start_city} is out of range (0 to {n - 1}).")

    # Collect the cities to visit, excluding the starting city.
    cities = []

    for city in range(n):
        if city != start_city:
            cities.append(city)

    best_route = None
    shortest_distance = float("inf")

    # Check every possible visiting order.
    for order in permutations(cities):
        route = [start_city] + list(order) + [start_city]

        # Calculate the route distance using the matrix.
        total_distance = 0
        for i in range(len(route) - 1):
            total_distance += matrix[route[i]][route[i + 1]]

        if total_distance < shortest_distance:
            shortest_distance = total_distance
            best_route = route
    return best_route, shortest_distance

