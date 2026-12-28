"""
Travelling Salesperson Problem (TSP) - Python starter
Approach: brute-force search (fix city 0 as the starting city).
Input: number of cities, followed by an n x n distance matrix.
"""

from itertools import permutations


def calculate_tour_cost(distance, tour):
    """Return the total cost of a closed tour, including the return to start."""
    # TODO 2: Add the cost of returning from the final city to the first city.
    total = 0
    for i in range(len(tour) - 1):
        total += distance[tour[i]][tour[i + 1]]
    total += distance[tour[-1]][tour[0]]
    return total


def solve_tsp(distance):
    """Return (best_tour, best_cost). A tour should include the start city at both ends."""
    n = len(distance)

    if n == 0:
        return [], 0
    if n == 1:
        return [0, 0], distance[0][0]

    best_tour = None
    best_cost = float("inf")

    # Keep city 0 fixed; permute the remaining cities.
    for order in permutations(range(1, n)):
        tour = (0,) + order

        # TODO 3: Calculate the cost of this tour.
        cost = calculate_tour_cost(distance, tour)
        # TODO 4: If it is cheaper than best_cost, update best_cost and best_tour.
        if cost < best_cost:
            best_cost = cost
            best_tour = tour

    # TODO 5: Return the best tour with city 0 appended to close the cycle.
    return list(best_tour) + [0], best_cost


def main():
    n = int(input("Enter number of cities: "))
    print("Enter the distance matrix row by row:")
    distance = [list(map(int, input().split())) for _ in range(n)]

    tour, cost = solve_tsp(distance)
    if not tour:
        print("No tour found.")
    else:
        print("Best tour (cities numbered from 1):", " -> ".join(str(c + 1) for c in tour))
        print("Minimum tour cost:", cost)


if __name__ == "__main__":
    main()
