import math
from collections import Counter


def read_file() -> list[int]:
    with open("input.txt") as f:
        ids = [int(line) for line in f]
    return ids


def main():
    ids = read_file()
    counts = Counter(ids)
    part1 = math.prod(x for x, _ in counts.most_common(3))
    part2 = math.prod(x for x, _ in counts.most_common()[-3:])

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")


if __name__ == '__main__':
    main()
