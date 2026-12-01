from framework.aoc import *

FIELD, START, _ = INPUT.field_se()
SPLITTER = "^"


def star1() -> Output:
    beams = [START.x]
    split_count = 0

    for y in range(START.y + 1, FIELD.height):
        new_beams = []

        for beam_x in beams:
            if (beam_x, y) not in FIELD:
                continue

            if FIELD[beam_x, y] == SPLITTER:
                new_beams.append(beam_x - 1)
                new_beams.append(beam_x + 1)

                split_count += 1
            else:
                new_beams.append(beam_x)

        new_beams = list(set(new_beams))

        beams = new_beams

    return split_count


@cache
def __count(x: int, y: int) -> int:
    if (x, y) not in FIELD:
        return 1

    if FIELD[x, y] == SPLITTER:
        return __count(x - 1, y + 1) + __count(x + 1, y + 1)
    else:
        return __count(x, y + 1)


def star2() -> Output:
    return __count(START.x, START.y)


if __name__ == '__main__':
    run(star1, star2)
