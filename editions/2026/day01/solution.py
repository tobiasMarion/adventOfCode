import sys
from collections import Counter
from math import prod

counters: Counter[str] = Counter()

for line in sys.stdin:
    item_id = line.strip()

    if not item_id:
        break

    counters[item_id] += 1

most_common_ids = [item_id for item_id, _ in counters.most_common(3)]
answer1 = prod(int(item_id) for item_id in most_common_ids)

least_common_ids = [item_id for item_id, _ in counters.most_common()[:-4:-1]]
answer2 = prod(int(item_id) for item_id in least_common_ids)

print("Puzzle Answer:")
print(f"\t Part 1: {answer1}")
print(f"\t Part 2: {answer2}")
