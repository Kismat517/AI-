/*
 * Travelling Salesperson Problem (TSP) - C starter
 * Approach: brute-force search, keeping city 0 fixed.
 * Input: n followed by an n x n distance matrix.
 *
 * TODO sections are intentionally incomplete.
 */

#include <stdio.h>
#include <limits.h>

#define MAX_CITIES 10

int n;
int distance[MAX_CITIES][MAX_CITIES];
int current_path[MAX_CITIES];
int best_path[MAX_CITIES];
int used[MAX_CITIES];
long long best_cost = LLONG_MAX;

void search_tours(int depth, int current_city, long long cost_so_far) {
    /* depth is the number of cities currently placed in current_path. */

    if (depth == n) {
        /* TODO 1: Add the return-edge cost from current_city to city 0. */
        /* TODO 2: If total cost is smaller than best_cost, save the path. */
        return;
    }

    for (int next_city = 1; next_city < n; next_city++) {
        if (!used[next_city]) {
            /* TODO 3: Mark next_city as used and append it to current_path. */
            /* TODO 4: Recursively explore the partial tour with updated cost. */
            /* TODO 5: Backtrack: unmark next_city. */
        }
    }
}

int main(void) {
    printf("Enter number of cities (1-%d): ", MAX_CITIES);
    if (scanf("%d", &n) != 1 || n < 1 || n > MAX_CITIES) {
        printf("Invalid number of cities.\\n");
        return 1;
    }

    printf("Enter the distance matrix:\\n");
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (scanf("%d", &distance[i][j]) != 1 || distance[i][j] < 0) {
                printf("Invalid distance matrix.\\n");
                return 1;
            }
        }
    }

    current_path[0] = 0;
    used[0] = 1;

    if (n == 1) {
        best_path[0] = 0;
        best_cost = distance[0][0];
    } else {
        search_tours(1, 0, 0);
    }

    if (best_cost == LLONG_MAX) {
        printf("No tour found.\\n");
    } else {
        printf("Best tour (cities numbered from 1): ");
        for (int i = 0; i < n; i++) {
            printf("%d -> ", best_path[i] + 1);
        }
        printf("1\\n");
        printf("Minimum tour cost: %lld\\n", best_cost);
    }

    return 0;
}
