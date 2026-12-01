from framework.aoc import *
from framework.inputs import StringInput

# INPUT = StringInput("100756")

numbers = [int(line) for line in INPUT.lines]


def fuel(mass: int) -> int:
    return mass // 3 - 2


def star1() -> int:
    return sum(fuel(number) for number in numbers)


def star2() -> Output:
    result = 0

    for number in numbers:
        number_fuel = fuel(number)
        next_fuel = number_fuel

        while True:
            next_fuel = fuel(next_fuel)

            if next_fuel <= 0:
                break
            else:
                number_fuel += next_fuel

        result += number_fuel

    return result

# 4874683 -- high


if __name__ == '__main__':
    run(star1, star2)
