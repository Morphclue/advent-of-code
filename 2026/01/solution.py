import math
from collections import Counter


def read_file() -> list[int]:
    with open("input.txt") as f:
        ids = [int(line) for line in f]
    return ids


def main():
    ids = read_file()
    counts = Counter(ids)
    result = math.prod(x for x, _ in counts.most_common(3))
    print(result)


if __name__ == '__main__':
    main()
