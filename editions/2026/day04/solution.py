import sys

WILDCARD = '?'


def get_words() -> list[str]:
    words: list[str] = []

    for line in sys.stdin:
        row = line.strip()

        if row:
            words.append(row)

    return words


def fits_period(word: str, period: int) -> bool:
    constraints: list[str | None] = [None] * period

    for index, letter in enumerate(word):
        if letter == WILDCARD:
            continue

        slot = index % period

        if constraints[slot] is not None and constraints[slot] != letter:
            return False

        constraints[slot] = letter

    return True


def get_min_command(word: str) -> int:
    for period in range(1, len(word)):
        if fits_period(word, period):
            return period

    return len(word)


words = get_words()

answer1 = sum(map(get_min_command, words))
answer2 = get_min_command(''.join(words))

print('Puzzle Answer:')
print(f'\t Part 1: {answer1}')
print(f'\t Part 2: {answer2}')
