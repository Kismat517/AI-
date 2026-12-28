# Undergraduate AI Search Assignment: Starter Code

## Topics
1. Travelling Salesperson Problem (TSP)
2. Water Jug Problem

The starter files are provided in both Python and C. Complete every `TODO`, compile/run the programs, and submit source code plus a short explanation of your approach and test results.

## Suggested approach
- **TSP:** Use brute-force search over all possible city orders for a small number of cities. The first city is fixed as the starting/ending city. Find the minimum-cost tour.
- **Water Jug:** Model each state as `(jug1_amount, jug2_amount)`. Use Breadth-First Search (BFS) to find a sequence of valid actions from `(0, 0)` to a state where either jug contains the target amount.

## TSP input
Enter the number of cities, followed by an `n x n` distance matrix. The diagonal should be zero and distances should be non-negative.

Example:
```text
4
0 10 15 20
10 0 35 25
15 35 0 30
20 25 30 0
```
Expected minimum tour cost: `80` (one optimal tour is 1 -> 2 -> 4 -> 3 -> 1).

## Water Jug input
Enter the capacities of jug A and jug B, followed by the target amount.

Example:
```text
4 3 2
```
One valid solution is to reach a state in which either jug contains 2 litres.

## Learning outcomes
- Represent a problem as states, actions/operators, initial state, goal test, and path cost.
- Implement a basic search strategy.
- Trace and explain the solution path.
- Discuss time and space complexity.

## Submission
1. Completed Python and C source files.
2. Output for at least two test cases per problem, including one unsolvable Water Jug case.
3. Brief explanation of state representation, operators, goal test, and search strategy.
4. A short note on limitations of brute-force TSP and BFS.

## Notes
- TSP brute force is suitable only for a small number of cities because the number of tours grows factorially.
- For the Water Jug Problem, BFS returns a shortest solution in number of actions when each action has equal cost.
- For the classic two-jug problem, a target is reachable only if it does not exceed the larger capacity and is divisible by `gcd(capacity_A, capacity_B)` (with the zero-capacity edge cases handled appropriately).
