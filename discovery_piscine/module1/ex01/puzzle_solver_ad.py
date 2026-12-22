import sys
import random
import heapq
from collections import deque


GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def generate_puzzle():
    if len(sys.argv) == 1:
        numbers = list(range(9))
        random.shuffle(numbers)
        return tuple(numbers)

    try:
        numbers = tuple(map(int, sys.argv[1:]))

        if sorted(numbers) != list(range(9)):
            raise ValueError

        return numbers

    except ValueError:
        print("Error: Enter numbers from 0 to 8 exactly once.")
        sys.exit(1)


def print_puzzle(state):
    for i in range(0, 9, 3):
        print(*state[i:i + 3])


def is_solvable(state):
    numbers = [number for number in state if number != 0]
    inversions = 0

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] > numbers[j]:
                inversions += 1

    return inversions % 2 == 0


def get_neighbors(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_index = new_row * 3 + new_col

            neighbor = list(state)
            neighbor[zero], neighbor[new_index] = (
                neighbor[new_index], neighbor[zero]
            )

            yield tuple(neighbor)


def manhattan_distance(state):
    distance = 0

    for index, number in enumerate(state):
        if number == 0:
            continue

        row, col = divmod(index, 3)
        goal_row, goal_col = divmod(number - 1, 3)

        distance += abs(row - goal_row)
        distance += abs(col - goal_col)

    return distance


def reconstruct_path(parents, current):
    path = []

    while parents[current] is not None:
        path.append(current)
        current = parents[current]

    return path[::-1]


def greedy_search(initial, reverse=False):
    queue = [(manhattan_distance(initial), initial)]
    parents = {initial: None}

    while queue:
        _, current = heapq.heappop(queue)

        if current == GOAL:
            return reconstruct_path(parents, current)

        neighbors = list(get_neighbors(current))

        if reverse:
            neighbors.reverse()

        for neighbor in neighbors:
            if neighbor not in parents:
                parents[neighbor] = current
                priority = manhattan_distance(neighbor)

                heapq.heappush(
                    queue, (priority, neighbor)
                )

    return None

def bfs(initial, blocked=None):
    queue = deque([initial])
    parents = {initial: None}
    solution = None

    while queue:
        current = queue.popleft()

        if current == GOAL and solution is None:
            solution = reconstruct_path(parents, current)

        for neighbor in get_neighbors(current):
            if (current, neighbor) == blocked:
                continue

            if neighbor not in parents:
                parents[neighbor] = current
                queue.append(neighbor)

    return solution


def main():
    initial = generate_puzzle()

    print("Initial state of the puzzle:")
    print_puzzle(initial)

    print("\nSolving the puzzle...")

    if not is_solvable(initial):
        print("\nPuzzle is unsolvable!")
        return

    shortest = bfs(initial)

    if shortest is None:
        print("\nPuzzle is unsolvable!")
        return

    solutions = []

    def add_solution(path):
        if path is not None and path not in solutions:
            solutions.append(path)
            print(f"Solving in {len(path)} moves")

    if shortest:
        alternative = bfs(
            initial,
            blocked=(initial, shortest[0])
        )

        add_solution(alternative)
        add_solution(greedy_search(initial))
        add_solution(greedy_search(initial, True))

    add_solution(shortest)

    best = min(solutions, key=len)

    print(f"\nShortest path found: {len(best)} moves")

    for i, state in enumerate(best, 1):
        print(f"\nStep {i}:")
        print_puzzle(state)


if __name__ == "__main__":
    main()