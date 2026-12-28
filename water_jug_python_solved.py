"""
Water Jug Problem - Python starter
Approach: Breadth-First Search (BFS).
A state is (amount_in_A, amount_in_B).
Input: capacity_A capacity_B target
"""

from collections import deque
from math import gcd


def get_next_states(state, capacity_a, capacity_b):
    """Return a list of (next_state, action_description) pairs."""
    a, b = state
    next_states = []

    if a < capacity_a:
        next_states.append(((capacity_a, b), "Fill jug A"))
    if b < capacity_b:
        next_states.append(((a, capacity_b), "Fill jug B"))
    if a > 0:
        next_states.append(((0, b), "Empty jug A"))
    if b > 0:
        next_states.append(((a, 0), "Empty jug B"))

    amount = min(a, capacity_b - b)
    if amount > 0:
        next_states.append(((a - amount, b + amount), "Pour A into B"))

    amount = min(b, capacity_a - a)
    if amount > 0:
        next_states.append(((a + amount, b - amount), "Pour B into A"))

    return next_states


def solve_water_jug(capacity_a, capacity_b, target):
    """Return a list of (state, action) pairs, or None if no solution exists."""
    start = (0, 0)

    if capacity_a < 0 or capacity_b < 0 or target < 0:
        return None
    if target > max(capacity_a, capacity_b):
        return None
    if target == 0:
        return [(start, "Start")]

    divisor = gcd(capacity_a, capacity_b)
    if divisor == 0 or target % divisor != 0:
        return None

    queue = deque([start])
    visited = {start}
    parent = {start: None}
    action_used = {}

    goal = None

    while queue:
        current = queue.popleft()

        if current[0] == target or current[1] == target:
            goal = current
            break

        for next_state, action in get_next_states(current, capacity_a, capacity_b):
            if next_state not in visited:
                visited.add(next_state)
                parent[next_state] = current
                action_used[next_state] = action
                queue.append(next_state)

    if goal is None:
        return None

    path = []
    current = goal
    while current is not None:
        action = "Start" if parent[current] is None else action_used[current]
        path.append((current, action))
        current = parent[current]
    path.reverse()
    return path


def main():
    capacity_a, capacity_b, target = map(
        int, input("Enter capacity_A capacity_B target: ").split()
    )

    solution = solve_water_jug(capacity_a, capacity_b, target)

    if solution is None:
        print("No solution exists.")
    else:
        print("Solution:")
        for state, action in solution:
            print(f"{action}: Jug A = {state[0]}, Jug B = {state[1]}")


if __name__ == "__main__":
    main()
