from collections import Counter

WAYPOINTS_ORDER = ('r', 'o', 'y', 'g', 'b', 'v')
START_WAYPOINT = WAYPOINTS_ORDER[0]

# Starting at the first waypoint, walking the order backwards maximizes the distance
LONGEST_ROUTE_ORDER = (START_WAYPOINT, *reversed(WAYPOINTS_ORDER[1:]))

DISTANCES: dict[str, dict[str, int]] = {}

for origin_index, origin in enumerate(WAYPOINTS_ORDER):
    DISTANCES[origin] = {}

    for destination_index, destination in enumerate(WAYPOINTS_ORDER):
        distance = (destination_index - origin_index) % len(WAYPOINTS_ORDER)

        DISTANCES[origin][destination] = distance or len(WAYPOINTS_ORDER)


def walk(program: str) -> int:
    total_distance = 0
    current_waypoint = START_WAYPOINT

    for next_waypoint in program:
        total_distance += DISTANCES[current_waypoint][next_waypoint]
        current_waypoint = next_waypoint

    return total_distance


def reorder_for_longest_route(program: str) -> str:
    waypoint_counts = Counter(program)
    reordered_program = ''

    for waypoint in LONGEST_ROUTE_ORDER:
        reordered_program += waypoint * waypoint_counts[waypoint]

    return reordered_program


program = input()

answer1 = walk(program)
answer2 = walk(reorder_for_longest_route(program))

print('Puzzle Answer:')
print(f'\t Part 1: {answer1}')
print(f'\t Part 2: {answer2}')
