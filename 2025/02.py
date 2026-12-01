from framework.aoc import *
from framework.funcs import chunks, same

ranges = [tuple([int(e) for e in rng.split("-")]) for rng in INPUT.line.split(",")]


def star1() -> Output:
    result = 0

    for start, end in ranges:
        for i in range(start, end + 1):
            str_id = str(i)
            str_id_len = len(str_id)

            first = str_id[:str_id_len // 2]
            second = str_id[str_id_len // 2:]

            if first == second:
                result += i

    return result


def star2() -> Output:
    result = 0

    for start, end in ranges:
        for i in range(start, end + 1):
            str_id = str(i)
            str_id_len = len(str_id)

            for part_len in reversed(range(str_id_len // 2)):
                part_len += 1

                if str_id_len % part_len != 0:
                    continue

                parts = list(chunks(str_id, part_len))

                if same(parts):
                    print(i)
                    result += i

                    break

    return result


if __name__ == '__main__':
    run(star1, star2)
