import sys
import random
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


def solve_puzzle(initial):
    queue = deque([initial])
    parents = {initial: None}

    while queue:
        current = queue.popleft()

        if current == GOAL:
            path = []

            while parents[current] is not None:
                path.append(current)
                current = parents[current]

            return path[::-1]

        for neighbor in get_neighbors(current):
            if neighbor not in parents:
                parents[neighbor] = current
                queue.append(neighbor)

    return None


def main():
    initial = generate_puzzle()

    print("Initial state of the puzzle:")
    print_puzzle(initial)

    print("\nSolving the puzzle...")

    if not is_solvable(initial):
        print("\nPuzzle is unsolvable!")
        return

    solution = solve_puzzle(initial)

    if solution is None:
        print("\nPuzzle is unsolvable!")
        return

    print(f"Solution found in {len(solution)} steps.")

    for i, state in enumerate(solution, 1):
        print(f"\nStep {i}:")
        print_puzzle(state)


if __name__ == "__main__":
    main()