from typing import List

from framework.aoc import *

banks = [[int(c) for c in line] for line in INPUT.lines]


def __get_max_number(bank: List[int], digits_count: int) -> int:
    result = 0
    start_index = -1
    bank_size = len(bank)

    for digit in reversed(range(digits_count)):
        end_index = bank_size - digit
        candidate = max(bank[start_index + 1:end_index])
        start_index = bank.index(candidate, start_index + 1)

        result = result * 10 + candidate

    return result


def __get_total_joltage(digits_count: int) -> int:
    result = 0

    for bank in banks:
        result += __get_max_number(bank, digits_count)

    return result


def star1() -> Output:
    return __get_total_joltage(2)


def star2() -> Output:
    return __get_total_joltage(12)


if __name__ == '__main__':
    run(star1, star2)
