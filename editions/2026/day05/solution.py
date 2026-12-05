import re
from collections.abc import Callable
from dataclasses import dataclass

type Operation = Callable[[int], int]
type OperationBuilder = Callable[[re.Match[str]], Operation]

INITIAL_NUMBER = 0
MAX_PRESSES = 3
MAX_NUMBER = 9999


def append_digit(digit: int) -> Operation:
    def operation(number: int) -> int:
        return int(str(number) + str(digit))

    return operation


def multiply_by(amount: int) -> Operation:
    def operation(number: int) -> int:
        return number * amount

    return operation


def divide_by(amount: int) -> Operation:
    def operation(number: int) -> int:
        return number // amount

    return operation


def replace_digit(old_digit: int, new_digit: int) -> Operation:
    def operation(number: int) -> int:
        return int(str(number).replace(str(old_digit), str(new_digit)))

    return operation


def to_octal(number: int) -> int:
    return int(f'{number:o}')


def remove_last_digit(number: int) -> int:
    remaining_digits = str(number)[:-1]

    if not remaining_digits:
        return 0

    return int(remaining_digits)


OPERATION_PATTERNS: tuple[tuple[re.Pattern[str], OperationBuilder], ...] = (
    (
        re.compile(r'\[(?P<digit>\d)\]'),
        lambda match: append_digit(int(match['digit'])),
    ),
    (
        re.compile(r'\[\*(?P<amount>\d+)\]'),
        lambda match: multiply_by(int(match['amount'])),
    ),
    (
        re.compile(r'\[/(?P<amount>\d+)\]'),
        lambda match: divide_by(int(match['amount'])),
    ),
    (
        re.compile(r'\[(?P<old_digit>\d)->(?P<new_digit>\d)\]'),
        lambda match: replace_digit(int(match['old_digit']), int(match['new_digit'])),
    ),
    (
        re.compile(r'\[oct\]'),
        lambda _: to_octal,
    ),
    (
        re.compile(r'\[bksp\]'),
        lambda _: remove_last_digit,
    ),
)


def parse_operation(token: str) -> Operation:
    for pattern, build_operation in OPERATION_PATTERNS:
        match = pattern.fullmatch(token)

        if match:
            return build_operation(match)

    raise ValueError(f'Unknown operation: {token}')


def is_within_limit(number: int) -> bool:
    return number <= MAX_NUMBER


@dataclass(frozen=True, slots=True)
class Microwave:
    buttons: tuple[Operation, ...]

    def press_once(self, numbers: set[int]) -> set[int]:
        next_numbers: set[int] = set()

        for number in numbers:
            for button in self.buttons:
                next_numbers.add(button(number))

        return next_numbers

    def get_reachable_numbers_with_exactly(
        self, initial_numbers: set[int], presses: int
    ) -> set[int]:
        numbers = initial_numbers

        for _ in range(presses):
            numbers = self.press_once(numbers)

        return numbers

    def get_reachable_numbers_with_up_to(
        self, initial_numbers: set[int], max_presses: int
    ) -> set[int]:
        numbers = initial_numbers
        reachable_numbers = set(initial_numbers)

        for _ in range(max_presses):
            numbers = self.press_once(numbers)
            reachable_numbers |= numbers

        return reachable_numbers

    def get_all_reachable_numbers(self, initial_numbers: set[int]) -> set[int]:
        reachable_numbers = set(initial_numbers)
        frontier = set(initial_numbers)

        while frontier:
            next_numbers = set(filter(is_within_limit, self.press_once(frontier)))
            frontier = next_numbers - reachable_numbers
            reachable_numbers |= frontier

        return reachable_numbers


microwave = Microwave(tuple(map(parse_operation, input().split())))

answer1 = sum(microwave.get_reachable_numbers_with_up_to({INITIAL_NUMBER}, MAX_PRESSES))
answer2 = sum(microwave.get_all_reachable_numbers({INITIAL_NUMBER}))

print('Puzzle Answer:')
print(f'\t Part 1: {answer1}')
print(f'\t Part 2: {answer2}')
