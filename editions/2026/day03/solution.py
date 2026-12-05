import sys

type Forest = list[list[str]]


def get_puzzle_map() -> Forest:
    forest: list[list[str]] = []

    for line in sys.stdin:
        row = line.strip()

        if not row:
            continue

        forest.append(list(row))

    return forest


# Brute force: checks every possible square, O(n³)


def is_square(
    top_left: str, top_right: str, bottom_right: str, bottom_left: str
) -> bool:
    return '#' == top_left == top_right == bottom_right == bottom_left


def count_squares_brute_force(forest: Forest, size: int | None = None) -> int:
    if size == 0:
        return 0

    if not size:
        size = len(forest)

    possible_corners = len(forest) - size

    new_squares = 0
    for top in range(0, possible_corners):
        for left in range(0, possible_corners):
            top_left = forest[top][left]
            top_right = forest[top][left + size]
            bottom_right = forest[top + size][left + size]
            bottom_left = forest[top + size][left]

            if is_square(top_left, top_right, bottom_right, bottom_left):
                new_squares += 1

    return new_squares + count_squares_brute_force(forest, size - 1)


def count_rotated_squares_brute_force(forest: Forest) -> int:
    height = len(forest)
    width = len(forest[0])

    # A side going (step_x, step_y) from the top corner describes the square.
    # Keeping step_x >= 1 and step_y >= 0 counts every square exactly once,
    # and step_y == 0 gives back the axis aligned squares from part 1
    squares = 0
    for step_x in range(1, width):
        for step_y in range(0, height):
            for top_y in range(0, height - step_x - step_y):
                for top_x in range(step_y, width - step_x):
                    top = forest[top_y][top_x]
                    right = forest[top_y + step_y][top_x + step_x]
                    bottom = forest[top_y + step_y + step_x][top_x + step_x - step_y]
                    left = forest[top_y + step_x][top_x - step_y]

                    if is_square(top, right, bottom, left):
                        squares += 1

    return squares


# Optimized: starts from pairs of trees
#
# TODO:
# - Collect the tree coordinates once and iterate over pairs of trees instead
#   of every (step_x, step_y, top_x, top_y) combination
# - For each pair, derive the other two corners and look them up in a set,
#   bringing the cost down to O(trees²)
# - Make count_squares_brute_force iterative instead of recursive


forest_map = get_puzzle_map()

print('Puzzle Answer:')
print(f'\t Part 1 (brute force): {count_squares_brute_force(forest_map)}')
print(f'\t Part 2 (brute force): {count_rotated_squares_brute_force(forest_map)}')
