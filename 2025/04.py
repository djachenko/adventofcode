from copy import copy
from typing import Any

from framework.aoc import *
from framework.funcs import count_if
from framework.structures import Point, Field

FIELD = INPUT.field()
ROLL = "@"


def __rolls_to_remove(field: Field) -> list[Any]:
    rolls_to_remove = []

    for x, y in field:
        point = Point(x, y)

        if field[point] != ROLL:
            continue

        point_score = count_if(point.adjacent_neighbours(1), lambda n: field[n] == ROLL)

        if point_score < 4:
            rolls_to_remove.append(point)

    return rolls_to_remove


def star1() -> Output:
    return len(__rolls_to_remove(FIELD))


def star2() -> Output:
    field = copy(FIELD)

    result = 0

    while True:
        rolls_to_remove = __rolls_to_remove(field)

        if len(rolls_to_remove) == 0:
            break

        result += len(rolls_to_remove)

        for point in rolls_to_remove:
            field[point] = Field.EMPTY

    return result


if __name__ == '__main__':
    run(star1, star2)
