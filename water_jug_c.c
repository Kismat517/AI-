/*
 * Water Jug Problem - C starter
 * Approach: BFS over states (amount in jug A, amount in jug B).
 * Input: capacity_A capacity_B target
 *
 * This starter uses a bounded state array. Each state is visited at most once.
 */

#include <stdio.h>

#define MAX_CAPACITY 100
#define MAX_STATES ((MAX_CAPACITY + 1) * (MAX_CAPACITY + 1))

typedef struct {
    int a;
    int b;
} State;

typedef struct {
    State state;
    int parent_index;
    char action[80];
} Node;

Node queue[MAX_STATES];
int visited[MAX_CAPACITY + 1][MAX_CAPACITY + 1];
int front = 0, rear = 0;

int same_state(State x, State y) {
    return x.a == y.a && x.b == y.b;
}

int add_state(State next, int parent, const char *action) {
    /* TODO 1: If next has already been visited, return 0. */
    /* TODO 2: Mark next visited, store state/parent/action in queue[rear]. */
    /* TODO 3: Increment rear and return 1. */
    return 0;
}

int is_goal(State s, int target) {
    /* TODO 4: Return true if either jug contains exactly target. */
    return 0;
}

void solve(int capacity_a, int capacity_b, int target) {
    State start = {0, 0};
    int goal_index = -1;

    /* TODO 5: Validate capacities and target; enforce MAX_CAPACITY. */
    add_state(start, -1, "Start");

    while (front < rear) {
        int current_index = front++;
        State s = queue[current_index].state;

        if (is_goal(s, target)) {
            goal_index = current_index;
            break;
        }

        /* TODO 6: Generate and add all valid successor states:
         *  - Fill A
         *  - Fill B
         *  - Empty A
         *  - Empty B
         *  - Pour A into B
         *  - Pour B into A
         * Use add_state(next_state, current_index, "action description").
         */

    }

    if (goal_index == -1) {
        printf("No solution exists.\\n");
        return;
    }

    /* TODO 7: Reconstruct the path by following parent_index from goal_index.
     * Since this follows goal-to-start order, either print recursively or
     * store the indices and print them in reverse order.
     * Print each state and its action.
     */
}

int main(void) {
    int capacity_a, capacity_b, target;

    printf("Enter capacity_A capacity_B target: ");
    if (scanf("%d %d %d", &capacity_a, &capacity_b, &target) != 3) {
        printf("Invalid input.\\n");
        return 1;
    }

    solve(capacity_a, capacity_b, target);
    return 0;
}
