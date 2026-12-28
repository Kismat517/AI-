"""Informed Search: Greedy Best First, A*, Hill Climbing, Simulated Annealing."""
import heapq
import math
import random

# Approximate road distances in km (for illustration)
ROADS = [
    ("Kathmandu", "Mugling", 110), ("Kathmandu", "Hetauda", 80),
    ("Mugling", "Pokhara", 96),    ("Mugling", "Bharatpur", 36),
    ("Hetauda", "Bharatpur", 80),  ("Hetauda", "Birgunj", 90),
    ("Bharatpur", "Butwal", 114),  ("Bharatpur", "Birgunj", 130),
    ("Pokhara", "Butwal", 160),
]
GRAPH = {}
for a, b, d in ROADS:
    GRAPH.setdefault(a, {})[b] = d
    GRAPH.setdefault(b, {})[a] = d

# Heuristic: approximate straight-line distance (km) to Butwal
H = {"Kathmandu": 184, "Mugling": 110, "Hetauda": 158, "Pokhara": 78,
     "Bharatpur": 97, "Birgunj": 160, "Butwal": 0}

def best_first(start, goal, use_cost):
    """use_cost=False: Greedy (f = h).  use_cost=True: A* (f = g + h)."""
    frontier = [(H[start], 0, start, [start])]
    visited = set()
    while frontier:
        _, g, node, path = heapq.heappop(frontier)
        if node == goal:
            return path, g
        if node in visited:
            continue
        visited.add(node)
        for nxt, d in GRAPH[node].items():
            if nxt not in visited:
                new_g = g + d
                f = H[nxt] + (new_g if use_cost else 0)
                heapq.heappush(frontier, (f, new_g, nxt, path + [nxt]))
    return None, None

# ---- Local search on the N-Queens problem ----
# state[col] = row of the queen in that column
def conflicts(state):
    n = len(state)
    return sum(1 for i in range(n) for j in range(i + 1, n)
               if state[i] == state[j] or abs(state[i] - state[j]) == j - i)

def neighbours(state):
    for col in range(len(state)):
        for row in range(len(state)):
            if row != state[col]:
                yield state[:col] + [row] + state[col + 1:]

def hill_climbing(state):
    steps = 0
    while True:
        best = min(neighbours(state), key=conflicts)
        if conflicts(best) >= conflicts(state):   # no improvement: stop
            return state, steps
        state, steps = best, steps + 1

def simulated_annealing(state, temp=10.0, cooling=0.995, min_temp=0.001):
    steps = 0
    while temp > min_temp and conflicts(state) > 0:
        nxt = random.choice(list(neighbours(state)))
        delta = conflicts(nxt) - conflicts(state)
        # always accept better moves; sometimes accept worse ones
        if delta < 0 or random.random() < math.exp(-delta / temp):
            state = nxt
        temp *= cooling
        steps += 1
    return state, steps

if __name__ == "__main__":
    for name, use_cost in (("Greedy Best First", False), ("A*", True)):
        path, cost = best_first("Kathmandu", "Butwal", use_cost)
        print(f"{name}: {' -> '.join(path)} ({cost} km)")

    random.seed(1)
    start = [random.randrange(8) for _ in range(8)]
    print(f"\n8-Queens start: {start}, conflicts = {conflicts(start)}")
    for name, search in (("Hill Climbing", hill_climbing),
                         ("Simulated Annealing", simulated_annealing)):
        state, steps = search(start)
        print(f"{name}: {state}, conflicts = {conflicts(state)}, steps = {steps}")
