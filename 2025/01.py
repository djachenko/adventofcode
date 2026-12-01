from framework.aoc import *

__LINES = [line.replace("R", "+").replace("L", "-") for line in INPUT.lines]


def star1() -> Output:
    current = 50
    count = 0

    for line in __LINES:
        shift = int(line)

        current = (current + shift) % 100

        if current == 0:
            count += 1

    return count


def star2() -> Output:
    current = 50
    count = 0

    for line in __LINES:
        shift = int(line)

        if shift < 0:
            step = -1
        else:
            step = 1

        for i in range(abs(shift)):
            current = (current + step) % 100

            if current == 0:
                count += 1

    return count


if __name__ == '__main__':
    run(star1, star2)
