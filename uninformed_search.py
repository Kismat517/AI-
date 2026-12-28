"""Uninformed Search: BFS and DFS on a simplified Nepal road map."""
from collections import deque

GRAPH = {
    "Kathmandu": ["Mugling", "Hetauda"],
    "Mugling":   ["Kathmandu", "Pokhara", "Bharatpur"],
    "Hetauda":   ["Kathmandu", "Bharatpur", "Birgunj"],
    "Pokhara":   ["Mugling", "Butwal"],
    "Bharatpur": ["Mugling", "Hetauda", "Butwal", "Birgunj"],
    "Birgunj":   ["Hetauda", "Bharatpur"],
    "Butwal":    ["Pokhara", "Bharatpur"],
}

def bfs(start, goal):
    queue = deque([[start]])          # FIFO queue of paths
    visited = {start}
    order = []
    while queue:
        path = queue.popleft()
        node = path[-1]
        order.append(node)
        if node == goal:
            return path, order
        for nxt in GRAPH[node]:
            if nxt not in visited:
                visited.add(nxt)
                queue.append(path + [nxt])
    return None, order

def dfs(start, goal):
    stack = [[start]]                 # LIFO stack of paths
    visited = set()
    order = []
    while stack:
        path = stack.pop()
        node = path[-1]
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        if node == goal:
            return path, order
        for nxt in reversed(GRAPH[node]):   # keeps left-to-right order
            if nxt not in visited:
                stack.append(path + [nxt])
    return None, order

if __name__ == "__main__":
    for name, search in (("BFS", bfs), ("DFS", dfs)):
        path, order = search("Kathmandu", "Butwal")
        print(f"{name}\n  Visit order: {', '.join(order)}")
        print(f"  Path: {' -> '.join(path)}\n")