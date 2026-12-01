from typing import Any, List

from framework.aoc import *
from framework.funcs import mul
from framework.structures import Point3D, DisjointSet

POINTS = [Point3D(*[int(i) for i in line.split(",")]) for line in INPUT.lines]


def __count_and_sort_distances() -> List[Tuple[Point3D, Point3D, int]]:
    distances = []

    for index, a in enumerate(POINTS):
        for b in POINTS[index + 1:]:
            distance = a.distance(b)

            distances.append((a, b, distance))

    distances.sort(key=lambda x: x[2])

    return distances


DISTANCES = __count_and_sort_distances()


def star1() -> Output:
    grouper = DisjointSet()

    for a, b, _ in DISTANCES[:1000]:
        grouper.update(a)
        grouper.update(b)

        grouper.join(a, b)

    sets = grouper.sets()
    sets.sort(key=lambda x: len(x), reverse=True)

    largest_sets = sets[:3]
    largest_sets_lengths = [len(ls) for ls in largest_sets]

    return mul(largest_sets_lengths)


def star2() -> Output:
    grouper = DisjointSet()

    for point in POINTS:
        grouper.update(point)

    for a, b, _ in DISTANCES:
        grouper.join(a, b)

        if len(grouper.sets()) == 1:
            return a.x * b.x

    return None


if __name__ == '__main__':
    run(star1, star2)
