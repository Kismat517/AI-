"""Game Search: MiniMax with Alpha-Beta Pruning on a game tree."""
import math

# Inner lists are decision nodes; numbers are leaf utility values
TREE = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]

def alphabeta(node, maximizing, alpha=-math.inf, beta=math.inf, name="root"):
    if isinstance(node, int):
        print(f"  leaf {name} = {node}")
        return node
    best = -math.inf if maximizing else math.inf
    for i, child in enumerate(node):
        value = alphabeta(child, not maximizing, alpha, beta, f"{name}.{i}")
        if maximizing:
            best = max(best, value)
            alpha = max(alpha, best)
        else:
            best = min(best, value)
            beta = min(beta, best)
        if alpha >= beta:
            for j in range(i + 1, len(node)):
                print(f"  PRUNED {name}.{j} (alpha={alpha}, beta={beta})")
            break
    return best

if __name__ == "__main__":
    print("Evaluating (MAX moves first):")
    print("Optimal value:", alphabeta(TREE, True))