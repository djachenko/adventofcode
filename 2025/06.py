from itertools import zip_longest
from typing import List

from framework.aoc import *
from framework.funcs import mul

ACTIONS = {
    "*": mul,
    "+": sum,
}


def __run_math(problems: List[Tuple[str, List[int]]]) -> Output:
    grand_total = 0

    for sign, values in problems:
        grand_total += ACTIONS[sign](values)

    return grand_total


def star1() -> Output:
    token_lines = []

    for line in INPUT.lines:
        while "  " in line:
            line = line.replace("  ", " ")

        tokens = line.split()
        token_lines.append(tokens)

    problems_tuples = list(zip(*token_lines))
    problems = []

    for problem in problems_tuples:
        sign = problem[-1]
        values = problem[:-1]
        values = [int(value) for value in values]

        problems.append((sign, values))

    return __run_math(problems)


def star2() -> Output:
    values = list(zip_longest(*INPUT.lines[:-1], fillvalue=" "))
    values = ["".join(value) for value in values]

    values_sets = []
    value_set = []
    values.append("")

    for value in values:
        value = value.strip()

        if not value:
            value_set = [int(v) for v in value_set]
            values_sets.append(value_set)
            value_set = []
        else:
            value_set.append(value)

    signs = INPUT.lines[-1].split()

    assert len(signs) == len(values_sets)

    problems = list(zip(signs, values_sets))

    return __run_math(problems)


# 24092261450539 -- high
# 6846480843636


if __name__ == '__main__':
    run(star1, star2)
