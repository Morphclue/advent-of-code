from collections import Counter


def read_file() -> str:
    with open("input.txt") as f:
        return f.read().strip()


def calculate_distance(position: int, target: int, size: int) -> int:
    return (target - position) % size or size


def solve_algorithm(pattern: str, program: str) -> int:
    position = 0
    distance = 0

    for color in program:
        target = pattern.index(color)
        distance += calculate_distance(position, target, len(pattern))
        position = target

    return distance


def greedy_algorithm(pattern: str, program: str) -> int:
    counts = Counter(program)
    order = pattern[0] + pattern[:0:-1]
    sorted_program = ''.join(color * counts[color] for color in order)
    return solve_algorithm(pattern, sorted_program)


def main():
    pattern = 'roygbv'
    program = read_file()

    print("Part 1:", solve_algorithm(pattern, program))
    print("Part 2:", greedy_algorithm(pattern, program))


if __name__ == '__main__':
    main()
