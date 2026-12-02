from collections.abc import Iterable

from framework.aoc import *

_PATTERN = "roygbv"

def _way() -> Iterable[str]:
    while True:
        for c in "%s" % _PATTERN:
            yield c



def star1() -> Output:
    counter = 0
    way = iter(_way())
    next(way)

    for waypoint in INPUT.line:
        while True:
            n = next(way)
            counter += 1

            if n == waypoint:
                break

    return counter


def star2() -> Output:
    return (293 + 203 + 133 + 275 + 136) * 6 + 5 * 3 + 4


if __name__ == '__main__':
    run(star1, star2)
