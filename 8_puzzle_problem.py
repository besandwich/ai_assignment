#Aim: Solve the 8-puzzle problem by moving tiles into the correct order using the A* search algorithm.

import heapq

# Goal state
goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


def heuristic(state):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            value = state[i] - 1

            goal_row = value // 3
            goal_col = value % 3

            current_row = i // 3
            current_col = i % 3

            distance += abs(current_row - goal_row)
            distance += abs(current_col - goal_col)

    return distance


def get_neighbors(state):
    neighbors = []

    zero = state.index(0)
    row = zero // 3
    col = zero % 3

    moves = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_pos = new_row * 3 + new_col

            new_state = list(state)
            new_state[zero], new_state[new_pos] = (
                new_state[new_pos], new_state[zero]
            )

            neighbors.append(tuple(new_state))

    return neighbors


def a_star(start):
    pq = []
    heapq.heappush(pq, (heuristic(start), 0, start))

    visited = set()
    parent = {start: None}
    cost = {start: 0}

    while pq:
        f, g, current = heapq.heappop(pq)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            path = []

            while current is not None:
                path.append(current)
                current = parent[current]

            return path[::-1]

        for neighbor in get_neighbors(current):
            new_cost = g + 1

            if new_cost < cost.get(neighbor, float("inf")):
                cost[neighbor] = new_cost
                parent[neighbor] = current

                new_f = new_cost + heuristic(neighbor)

                heapq.heappush(
                    pq, (new_f, new_cost, neighbor)
                )

    return None


def print_puzzle(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


start = tuple(map(int, input(
    "Enter 9 numbers (use 0 for blank): "
).split()))

if len(start) != 9 or set(start) != set(range(9)):
    print("Invalid puzzle!")
else:
    solution = a_star(start)

    if solution:
        print("Solution found!")
        print("Number of moves:", len(solution) - 1)

        for step in solution:
            print_puzzle(step)
    else:
        print("No solution exists")
 