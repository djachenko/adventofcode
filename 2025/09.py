from collections import defaultdict
from dataclasses import dataclass
from functools import cached_property
from itertools import product
from typing import Iterable, List

from framework.aoc import *
from framework.structures import Point


def find_tiles() -> Iterable[Point]:
    for line in INPUT.lines:
        coordinates = line.split(",")
        coordinates = [int(coord) for coord in coordinates]

        yield Point(*coordinates)


TILES = list(find_tiles())


def star1() -> Output:
    area = 0

    for a, b in product(TILES, repeat=2):
        current_area = abs(a.x - b.x + 1) * abs(a.y - b.y + 1)
        area = max(area, current_area)

    return area


@dataclass(frozen=True)
class Segment:
    a: Point
    b: Point

    @cached_property
    def dx(self) -> int:
        return self.a.x - self.b.x

    @cached_property
    def dy(self) -> int:
        return self.a.y - self.b.y

    @cached_property
    def is_vertical(self) -> bool:
        return self.dx == 0

    @cached_property
    def is_horizontal(self) -> bool:
        return self.dy == 0

    @cached_property
    def min_x(self) -> int:
        return min(self.a.x, self.b.x)

    @cached_property
    def max_x(self) -> int:
        return max(self.a.x, self.b.x)

    @cached_property
    def min_y(self) -> int:
        return min(self.a.y, self.b.y)

    @cached_property
    def max_y(self) -> int:
        return max(self.a.y, self.b.y)


def check_horizontals(a: Point, b: Point, sides: List[Segment]) -> bool:
    min_y = min(a.y, b.y)
    max_y = max(a.y, b.y)

    min_x = min(a.x, b.x)
    max_x = max(a.x, b.x)

    for side in sides:
        assert side.min_y == side.max_y

        if not (min_y < side.min_y < max_y):
            continue

        if side.max_x <= min_x:
            continue

        if max_x <= side.min_x:
            continue

        # print(f"h ({side.a.x}, {side.a.y}) - ({side.b.x}, {side.b.y})")

        return False

    return True


def check_verticals(a: Point, b: Point, sides: List[Segment]) -> bool:
    min_y = min(a.y, b.y)
    max_y = max(a.y, b.y)

    min_x = min(a.x, b.x)
    max_x = max(a.x, b.x)

    for side in sides:
        assert side.min_x == side.max_x

        if not (min_x < side.min_x < max_x):
            continue

        if side.max_y <= min_y:
            continue

        if max_y <= side.min_y:
            continue

        # print(f"v ({side.a.x}, {side.a.y}) - ({side.b.x}, {side.b.y}); {min_x}, {max_x}; {min_y}, {max_y}")
        return False

    return True


def star2() -> Output:
    areas = []

    for a, b in product(TILES, repeat=2):
        current_area = (abs(a.x - b.x) + 1) * (abs(a.y - b.y) + 1)
        areas.append((a, b, current_area))

    areas.sort(key=lambda x: x[2], reverse=True)

    poly_sides = [Segment(TILES[i], TILES[i + 1]) for i in range(-1, len(TILES) - 1)]

    verticals = []
    horizontals = []

    for side in poly_sides:
        if side.is_vertical:
            verticals.append(side)
        else:
            horizontals.append(side)

    for a, b, area in areas:
        if check_verticals(a, b, verticals) and check_horizontals(a, b, horizontals):
            return area

    return 0


if __name__ == '__main__':
    run(star1, star2)
