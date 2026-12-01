from copy import copy
from typing import Set, List

from framework.aoc import *


def __build_inputs() -> Tuple[List[Tuple[int, int]], Set[int]]:
    fresh_ids = []

    for line in INPUT.blocks[0]:
        if not line.strip():
            break

        start, end = [int(x) for x in line.split("-")]
        fresh_ids.append((start, end))

    available_ids = {int(line) for line in INPUT.blocks[1]}

    return fresh_ids, available_ids


FRESH_IDS, AVAILABLE_IDS = __build_inputs()


def star1() -> Output:
    count = 0

    for available_id in AVAILABLE_IDS:
        for start, end in FRESH_IDS:
            if start <= available_id <= end:
                count += 1

                break

    return count


def star2() -> Output:
    fresh_ids = copy(FRESH_IDS)
    fresh_ids.sort(key=lambda x: x[0])

    count = 0
    (current_start, current_end), *rest = fresh_ids

    for start, end in rest:

        if start <= current_end + 1:
            current_end = max(end, current_end)
        else:
            count += current_end - current_start + 1

            current_start = start
            current_end = end

    count += current_end - current_start + 1

    return count


# 326605588228931 -- low
# 345995423801866
# 42305198061002944
# 432894666619500 -- high

# 326 605 588 228 931


if __name__ == '__main__':
    run(star1, star2)
