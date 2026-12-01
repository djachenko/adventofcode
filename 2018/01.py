from framework.aoc import *

FREQUENCIES = [int(freq) for freq in INPUT.lines]


def star1() -> Output:
    return sum(FREQUENCIES)


def star2() -> Output:
    sum = 0
    cache = set()

    while True:
        for frequency in FREQUENCIES:
            sum += frequency

            if sum in cache:
                return sum
            else:
                cache.add(sum)


if __name__ == '__main__':
    run(star1, star2)
